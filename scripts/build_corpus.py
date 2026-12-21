#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must
be installed and authenticated. For every entry that links to a GitHub
repository, the script asks the GitHub API for the canonical owner/name,
star count, licence, last push time, archived flag and description.
Entries that link elsewhere (papers, Hugging Face pages, project sites) are
written with the GitHub columns left empty.

Usage: python3 scripts/build_corpus.py [--readme README.md] [--out data/corpus.csv]
"""

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]
# Sections that are navigation or boilerplate, not entries.
SKIP_SECTIONS = {"Contents", "Disclosure", "Contributing", "License"}
ENTRY_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)")
GITHUB_RE = re.compile(r"^https://github\.com/([^/\s]+)/([^/\s#?]+)/?$")


def parse_readme(path):
    """Yield (section, name, url) for every list entry under a level-2 heading."""
    section = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section is None or section in SKIP_SECTIONS:
            continue
        match = ENTRY_RE.match(line)
        if match:
            yield section, match.group("name"), match.group("url")


def github_repo(owner, repo):
    """Return repository metadata from the GitHub API via gh, or None."""
    result = subprocess.run(
        ["gh", "api", f"repos/{owner}/{repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"warning: gh api repos/{owner}/{repo} failed: {result.stderr.strip()}", file=sys.stderr)
        return None
    return json.loads(result.stdout)


def build_rows(readme):
    rows = []
    for section, name, url in parse_readme(readme):
        row = dict.fromkeys(COLUMNS, "")
        row.update(section=section, name=name, url=url)
        match = GITHUB_RE.match(url)
        if match:
            data = github_repo(match.group(1), match.group(2).removesuffix(".git"))
            if data:
                licence = data.get("license") or {}
                row.update(
                    owner_repo=data.get("full_name", ""),
                    stars=data.get("stargazers_count", ""),
                    license_spdx=licence.get("spdx_id") or "",
                    pushed_at=data.get("pushed_at") or "",
                    archived=str(bool(data.get("archived"))).lower(),
                    description_from_github=(data.get("description") or "").strip(),
                )
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "corpus.csv")
    args = parser.parse_args()

    rows = build_rows(args.readme)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    github = sum(1 for row in rows if row["owner_repo"])
    print(f"wrote {len(rows)} entries ({github} GitHub repositories) to {args.out}")


if __name__ == "__main__":
    main()
