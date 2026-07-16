from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


EXCLUDED = {
    ".git", "node_modules", "vendor", "target", "dist", "build", ".next",
    ".nuxt", ".dart_tool", ".gradle", "coverage", "__pycache__", "bin", "obj",
}
SOURCE_EXTS = {
    ".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte", ".css", ".scss", ".less",
    ".html", ".py", ".rs", ".go", ".dart", ".kt", ".java", ".cs", ".xaml",
    ".cpp", ".c", ".h", ".swift", ".sh", ".ps1",
}
UI_EXTS = {".tsx", ".jsx", ".vue", ".svelte", ".css", ".scss", ".less", ".html", ".xaml", ".dart", ".kt", ".swift"}

RULES = [
    ("critical", "electron-node-integration", r"nodeIntegration\s*:\s*true"),
    ("critical", "electron-isolation-disabled", r"contextIsolation\s*:\s*false"),
    ("high", "electron-web-security-disabled", r"webSecurity\s*:\s*false"),
    ("high", "electron-sandbox-disabled", r"sandbox\s*:\s*false"),
    ("high", "tls-verification-disabled", r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0"),
    ("high", "shell-execution", r"shell\s*=\s*True|shell\s*:\s*true"),
    ("high", "system-root-certificate", r"LocalMachine\\Root|Cert:\\LocalMachine\\Root"),
    ("high", "world-writable-docker-socket", r"chmod\s+666\s+/var/run/docker\.sock"),
    ("high", "placeholder-admin-credential", r"(ADMIN_PASSWORD|ADMIN_TOKEN|ROOT_PASSWORD)\s*[:=]\s*['\"]?CHANGE_ME"),
    ("medium", "docker-socket-readonly-misconception", r"/var/run/docker\.sock[^ \r\n]*:ro"),
    ("medium", "browser-all-urls", r"\"<all_urls>\""),
    ("medium", "synced-extension-secrets", r"chrome\.storage\.sync"),
    ("medium", "html-string-injection", r"dangerouslySetInnerHTML|\.innerHTML\s*=|v-html\s*="),
    ("medium", "public-bind", r"0\.0\.0\.0"),
    ("medium", "docker-socket", r"/var/run/docker\.sock"),
    ("medium", "wildcard-cors", r"allow_origins\s*=\s*\[\s*['\"]\*['\"]|Access-Control-Allow-Origin.{0,30}\*"),
]


def files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED for part in path.relative_to(root).parts):
            continue
        yield path


def read(path: Path) -> str:
    try:
        if path.stat().st_size > 2_000_000:
            return ""
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def audit(root: Path) -> dict:
    all_files = list(files(root))
    source = [p for p in all_files if p.suffix.lower() in SOURCE_EXTS]
    findings = []
    largest = []
    ui = Counter()
    tests = 0

    for path in source:
        text = read(path)
        rel = str(path.relative_to(root))
        rel_parts = {part.lower() for part in path.relative_to(root).parts}
        is_test = (
            "test" in path.name.lower()
            or bool(rel_parts & {"test", "tests", "__tests__", "spec", "fixtures"})
        )
        is_generated = path.name.endswith(".d.ts") or "generated" in rel_parts
        lines = text.count("\n") + 1
        largest.append((lines, rel))
        if is_test:
            tests += 1
        if not is_test and not is_generated and lines > 1500:
            findings.append({"severity": "high", "rule": "very-large-source-file", "file": rel, "line": 1, "detail": f"{lines} lines"})
        elif not is_test and not is_generated and lines > 800:
            findings.append({"severity": "medium", "rule": "large-source-file", "file": rel, "line": 1, "detail": f"{lines} lines"})

        if path.suffix.lower() in UI_EXTS:
            ui["hex_colors"] += len(re.findall(r"#[0-9a-fA-F]{3,8}\b", text))
            ui["magic_pixels"] += len(re.findall(r"(?<![\w.-])\d{2,4}px\b", text))
            ui["important"] += text.count("!important")
            ui["gradients"] += len(re.findall(r"(linear|radial)-gradient\s*\(", text, re.I))
            ui["blur"] += len(re.findall(r"backdrop-filter|blur\s*\(", text, re.I))
            ui["accessibility"] += len(re.findall(r"aria-[\w-]+|Semantics\s*\(|contentDescription\s*=|AutomationProperties\.", text))

        if not is_test and not bool(rel_parts & {"docs", "examples", ".agents", ".claude"}):
            for severity, rule, pattern in RULES:
                for match in list(re.finditer(pattern, text, re.I))[:3]:
                    findings.append({
                        "severity": severity,
                        "rule": rule,
                        "file": rel,
                        "line": text.count("\n", 0, match.start()) + 1,
                        "detail": "",
                    })

    runtime_files = []
    for path in all_files:
        parts = {part.lower() for part in path.relative_to(root).parts}
        if parts & {"test", "tests", "__tests__", "spec", "fixtures", "docs", "examples", ".agents", ".claude"}:
            continue
        if path.suffix.lower() in {".yml", ".yaml", ".toml", ".json", ".go", ".js", ".ts", ".py"} or path.name == "Dockerfile":
            runtime_files.append(path)
    text_blob = "\n".join(read(p) for p in runtime_files)
    if re.search(r"0\.0\.0\.0", text_blob) and re.search(r"/var/run/docker\.sock", text_blob):
        findings.append({
            "severity": "critical",
            "rule": "public-docker-management-surface",
            "file": "(repository)",
            "line": 1,
            "detail": "Public binding and Docker socket access coexist; verify authentication and authorization.",
        })
    elif re.search(r"/var/run/docker\.sock", text_blob):
        published_ports = re.search(r"ports\s*:\s*(?:\r?\n\s*-\s*)?[\"']?(?!127\.0\.0\.1:)\d{2,5}:\d{2,5}", text_blob, re.I)
        if published_ports:
            findings.append({
                "severity": "critical",
                "rule": "published-docker-management-surface",
                "file": "(repository)",
                "line": 1,
                "detail": "A host port is published while the service has Docker socket access; verify bind scope, authentication, CSRF protection, and audit logging.",
            })

    names = {p.name.lower() for p in all_files}
    rels = {str(p.relative_to(root)).replace("\\", "/").lower() for p in all_files}
    hygiene = {
        "readme": any(n.startswith("readme") for n in names),
        "license": any(n.startswith("license") for n in names),
        "security_policy": any(r.endswith("security.md") for r in rels),
        "contributing": any(n.startswith("contributing") for n in names),
        "lockfile": any(n in names for n in {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "cargo.lock", "pubspec.lock", "poetry.lock", "uv.lock"}),
        "ci": any(r.startswith(".github/workflows/") for r in rels),
    }
    for key, present in hygiene.items():
        if not present:
            severity = "medium" if key in {"readme", "license", "lockfile"} else "low"
            findings.append({"severity": severity, "rule": f"missing-{key}", "file": "(repository)", "line": 1, "detail": ""})

    generated_markers = [r for r in rels if any(marker in r for marker in (".manus", "__manus__", "component-showcase", "debug-collector"))]
    for rel in sorted(generated_markers)[:20]:
        findings.append({"severity": "medium", "rule": "generated-residue", "file": rel, "line": 1, "detail": ""})

    largest.sort(reverse=True)
    counts = Counter(item["severity"] for item in findings)
    internal_rules = {"missing-readme", "missing-license", "generated-residue"}
    requires_internal = any(item["rule"] in internal_rules for item in findings)
    readiness = (
        "BLOCKED"
        if counts["critical"]
        else "INTERNAL"
        if counts["high"] or requires_internal
        else "BETA"
        if counts["medium"]
        else "READY"
    )
    return {
        "root": str(root),
        "readiness": readiness,
        "counts": dict(counts),
        "source_files": len(source),
        "test_files": tests,
        "largest_files": [{"lines": n, "file": f} for n, f in largest[:12]],
        "ui_metrics": dict(ui),
        "hygiene": hygiene,
        "findings": findings,
    }


def markdown(result: dict) -> str:
    lines = [
        "# Software product quality gate",
        "",
        f"- Repository: `{result['root']}`",
        f"- Release readiness: **{result['readiness']}**",
        f"- Source files: {result['source_files']}",
        f"- Test files: {result['test_files']}",
        f"- Findings: {json.dumps(result['counts'], ensure_ascii=False)}",
        "",
        "## Largest source files",
        "",
        "| Lines | File |",
        "|---:|---|",
    ]
    lines += [f"| {item['lines']} | `{item['file']}` |" for item in result["largest_files"]]
    lines += ["", "## UI signals", "", "```json", json.dumps(result["ui_metrics"], ensure_ascii=False, indent=2), "```"]
    lines += ["", "## Repository hygiene", "", "```json", json.dumps(result["hygiene"], ensure_ascii=False, indent=2), "```"]
    lines += ["", "## Findings", "", "| Severity | Rule | Location | Detail |", "|---|---|---|---|"]
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    for item in sorted(result["findings"], key=lambda x: (order[x["severity"]], x["rule"], x["file"], x["line"])):
        location = f"`{item['file']}:{item['line']}`"
        lines.append(f"| {item['severity'].upper()} | {item['rule']} | {location} | {item['detail']} |")
    lines += ["", "Static findings require human confirmation. Passing this scan alone does not establish security or product quality.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo")
    parser.add_argument("--output")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.repo).resolve()
    if not root.is_dir():
        raise SystemExit(f"Not a directory: {root}")
    result = audit(root)
    content = json.dumps(result, ensure_ascii=False, indent=2) if args.json else markdown(result)
    if args.output:
        Path(args.output).write_text(content, encoding="utf-8")
    else:
        print(content)
    raise SystemExit(2 if result["readiness"] == "BLOCKED" else 1 if result["readiness"] == "INTERNAL" else 0)


if __name__ == "__main__":
    main()
