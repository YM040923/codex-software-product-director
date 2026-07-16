from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def gh_path(explicit: str | None) -> str:
    if explicit:
        return explicit
    env_path = os.getenv("GH_PATH")
    if env_path:
        return env_path
    found = shutil.which("gh")
    if found:
        return found
    raise SystemExit("GitHub CLI was not found. Install gh, add it to PATH, or pass --gh.")


def run_search(gh: str, query: str, limit: int) -> list[dict]:
    command = [
        gh,
        "api",
        "-X",
        "GET",
        "search/repositories",
        "-f",
        f"q={query}",
        "-f",
        "sort=stars",
        "-f",
        "order=desc",
        "-f",
        f"per_page={min(limit, 100)}",
        "-H",
        "Accept: application/vnd.github+json",
    ]
    completed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    if completed.returncode:
        message = completed.stderr.strip() or completed.stdout.strip()
        raise SystemExit(f"GitHub search failed: {message}")
    payload = json.loads(completed.stdout)
    return list(payload.get("items", []))[:limit]


def freshness_score(updated_at: str) -> float:
    try:
        updated = datetime.fromisoformat(updated_at.replace("Z", "+00:00"))
    except ValueError:
        return 0
    age_days = max(0, (datetime.now(timezone.utc) - updated).days)
    if age_days <= 30:
        return 4
    if age_days <= 180:
        return 3
    if age_days <= 365:
        return 2
    if age_days <= 730:
        return 1
    return 0


def candidate(row: dict) -> dict:
    stars = int(row.get("stargazers_count") or 0)
    forks = int(row.get("forks_count") or 0)
    issues = int(row.get("open_issues_count") or 0)
    license_info = row.get("license") or {}
    license_id = license_info.get("spdx_id") or "UNKNOWN"
    maintenance = freshness_score(str(row.get("updated_at") or ""))
    community = min(4.0, math.log10(stars + 1) + min(1.0, math.log10(forks + 1) / 2))
    license_score = 4 if license_id not in {"UNKNOWN", "NOASSERTION"} else 1
    issue_penalty = min(1.0, issues / max(stars, 20))
    score = round(maintenance * 0.35 + community * 0.35 + license_score * 0.3 - issue_penalty, 2)
    return {
        "name": row.get("full_name"),
        "url": row.get("html_url"),
        "description": (row.get("description") or "").replace("\n", " ").strip(),
        "language": row.get("language") or "",
        "stars": stars,
        "forks": forks,
        "open_issues": issues,
        "updated_at": row.get("updated_at"),
        "license": license_id,
        "archived": bool(row.get("archived")),
        "score": score,
    }


def markdown(query: str, rows: list[dict]) -> str:
    lines = [
        "# GitHub reference candidates",
        "",
        f"- Query: `{query}`",
        f"- Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "This is a discovery list, not a final recommendation. Inspect README, screenshots, source tree, tests, workflows, releases, issues, security boundaries, and license before adoption.",
        "",
        "| Score | Repository | Stars | Language | Updated | License | Description |",
        "|---:|---|---:|---|---|---|---|",
    ]
    for row in sorted(rows, key=lambda item: item["score"], reverse=True):
        description = row["description"].replace("|", "\\|")
        lines.append(
            f"| {row['score']} | [{row['name']}]({row['url']}) | {row['stars']} | "
            f"{row['language']} | {row['updated_at']} | {row['license']} | {description} |"
        )
    lines += [
        "",
        "## Shortlist roles",
        "",
        "- Product-flow reference:",
        "- Architecture reference:",
        "- UI/interaction reference:",
        "- Security/deployment reference:",
        "- Pattern to avoid:",
        "",
        "## Independent implementation boundary",
        "",
        "Record license compatibility and identify which ideas will be independently implemented before copying any code or assets.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Find GitHub repositories for product and engineering reference.")
    parser.add_argument("query", help="Focused GitHub repository search query.")
    parser.add_argument("--language")
    parser.add_argument("--topic", action="append", default=[])
    parser.add_argument("--min-stars", type=int, default=10)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--include-forks", action="store_true")
    parser.add_argument("--gh", help="Path to the gh executable.")
    parser.add_argument("--output")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    qualifiers = [args.query, f"stars:>={max(0, args.min_stars)}", "archived:false"]
    if not args.include_forks:
        qualifiers.append("fork:false")
    if args.language:
        qualifiers.append(f"language:{args.language}")
    qualifiers.extend(f"topic:{topic}" for topic in args.topic)
    query = " ".join(part for part in qualifiers if part)

    rows = [candidate(item) for item in run_search(gh_path(args.gh), query, max(1, min(args.limit, 100)))]
    content = json.dumps(rows, ensure_ascii=False, indent=2) if args.json else markdown(query, rows)
    if args.output:
        Path(args.output).write_text(content, encoding="utf-8")
    else:
        print(content)


if __name__ == "__main__":
    main()
