from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse


def resolve_gh(explicit: str | None) -> str:
    if explicit:
        return explicit
    if os.getenv("GH_PATH"):
        return os.environ["GH_PATH"]
    found = shutil.which("gh")
    if found:
        return found
    raise SystemExit("GitHub CLI was not found. Install gh, add it to PATH, or pass --gh.")


def api(gh: str, endpoint: str, query: str, limit: int, text_matches: bool = False) -> dict:
    command = [
        gh,
        "api",
        "-X",
        "GET",
        endpoint,
        "-f",
        f"q={query}",
        "-f",
        f"per_page={min(max(limit, 1), 100)}",
        "-H",
        "Accept: application/vnd.github+json",
    ]
    if text_matches:
        command += ["-H", "Accept: application/vnd.github.text-match+json"]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"{endpoint} failed")
    return json.loads(result.stdout)


def repo_name_from_api_url(value: str) -> str:
    path = urlparse(value).path.strip("/")
    return path.removeprefix("repos/") if path.startswith("repos/") else path


def clean(value: object, limit: int = 220) -> str:
    text = " ".join(str(value or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def repository_rows(payload: dict) -> list[dict]:
    rows = []
    for item in payload.get("items", []):
        license_info = item.get("license") or {}
        rows.append({
            "repo": item.get("full_name"),
            "url": item.get("html_url"),
            "path": "",
            "updated": item.get("updated_at"),
            "signal": f"★ {item.get('stargazers_count', 0)} · {item.get('language') or 'unknown'} · {license_info.get('spdx_id') or 'UNKNOWN'}",
            "summary": item.get("description") or "",
        })
    return rows


def code_rows(payload: dict) -> list[dict]:
    rows = []
    for item in payload.get("items", []):
        fragments = [
            match["fragment"]
            for match in item.get("text_matches") or []
            if match.get("fragment")
        ]
        rows.append({
            "repo": (item.get("repository") or {}).get("full_name"),
            "url": item.get("html_url"),
            "path": item.get("path") or item.get("name") or "",
            "updated": "",
            "signal": "code",
            "summary": " ".join(fragments),
        })
    return rows


def issue_rows(payload: dict) -> list[dict]:
    rows = []
    for item in payload.get("items", []):
        rows.append({
            "repo": repo_name_from_api_url(item.get("repository_url") or ""),
            "url": item.get("html_url"),
            "path": f"#{item.get('number')}",
            "updated": item.get("updated_at"),
            "signal": f"{item.get('state')} · {item.get('comments', 0)} comments",
            "summary": item.get("title") or "",
        })
    return rows


def section(title: str, rows: list[dict], error: str | None = None) -> list[str]:
    lines = ["", f"## {title}", ""]
    if error:
        return lines + [f"Search failed: `{clean(error, 500)}`", ""]
    if not rows:
        return lines + ["No results.", ""]
    lines += [
        "| Repository | Location | Signal | Updated | Evidence |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        repo = clean(row["repo"])
        linked = f"[{repo}]({row['url']})" if row.get("url") else repo
        lines.append(
            f"| {linked} | `{clean(row['path'])}` | {clean(row['signal'])} | "
            f"{clean(row['updated'])} | {clean(row['summary'])} |"
        )
    return lines


def qualifiers(args: argparse.Namespace, kind: str) -> str:
    parts = [args.query]
    if args.repo:
        parts.append(f"repo:{args.repo}")
    if args.org:
        parts.append(f"org:{args.org}")
    if args.language and kind in {"repositories", "code"}:
        parts.append(f"language:{args.language}")
    if args.path and kind == "code":
        parts.append(f"path:{args.path}")
    if args.filename and kind == "code":
        parts.append(f"filename:{args.filename}")
    if args.topic and kind == "repositories":
        parts.extend(f"topic:{topic}" for topic in args.topic)
    if kind == "repositories":
        parts += [f"stars:>={max(args.min_stars, 0)}", "archived:false"]
        if not args.include_forks:
            parts.append("fork:false")
    if kind == "issues" and not args.include_prs:
        parts.append("is:issue")
    return " ".join(part for part in parts if part)


def main() -> None:
    parser = argparse.ArgumentParser(description="Search GitHub repositories, code, and issues for implementation evidence.")
    parser.add_argument("query", help="Focused feature, symbol, error, API call, or product query.")
    parser.add_argument("--kind", choices=["all", "repositories", "code", "issues"], default="all")
    parser.add_argument("--repo")
    parser.add_argument("--org")
    parser.add_argument("--language")
    parser.add_argument("--path")
    parser.add_argument("--filename")
    parser.add_argument("--topic", action="append", default=[])
    parser.add_argument("--min-stars", type=int, default=5)
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--include-forks", action="store_true")
    parser.add_argument("--include-prs", action="store_true")
    parser.add_argument("--gh")
    parser.add_argument("--output")
    args = parser.parse_args()

    gh = resolve_gh(args.gh)
    kinds = ["repositories", "code", "issues"] if args.kind == "all" else [args.kind]
    parsers = {"repositories": repository_rows, "code": code_rows, "issues": issue_rows}
    endpoints = {"repositories": "search/repositories", "code": "search/code", "issues": "search/issues"}
    titles = {"repositories": "Repository candidates", "code": "Code evidence", "issues": "Issue and fix evidence"}

    output = [
        "# GitHub capability evidence",
        "",
        f"- Base query: `{args.query}`",
        f"- Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "Inspect surrounding source, revision/tag, tests, issues, dependency version, security assumptions, and license before adapting any result.",
    ]

    for kind in kinds:
        error = None
        rows: list[dict] = []
        try:
            payload = api(gh, endpoints[kind], qualifiers(args, kind), args.limit, text_matches=kind == "code")
            rows = parsers[kind](payload)
        except (RuntimeError, json.JSONDecodeError) as exc:
            error = str(exc)
        output += section(titles[kind], rows, error)

    output += [
        "",
        "## Adaptation record",
        "",
        "| Source | Revision/path | Version | What it proves | Planned adaptation | License |",
        "|---|---|---|---|---|---|",
        "",
        "## Assumptions and lifecycle",
        "",
        "- Initialization/setup:",
        "- Cleanup/cancellation:",
        "- Timeout/retry:",
        "- Error handling:",
        "- Version-specific behavior:",
        "",
    ]
    content = "\n".join(output)
    if args.output:
        Path(args.output).write_text(content, encoding="utf-8")
    else:
        print(content)


if __name__ == "__main__":
    main()
