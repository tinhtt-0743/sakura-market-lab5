#!/usr/bin/env python3
"""Render docs-src/*.md to the repo root, replacing {{KEY}} with a link to the issue created
for that backlog key and {{PROJECT_URL}} with the GitHub Project URL (from github-state.json)."""
import re

from github_api_helpers import OWNER, REPO, ROOT, load_state


def main():
    state = load_state()
    issues, project_url = state["issues"], state.get("project", {}).get("url", "(chưa tạo Project)")
    missing = set()

    def link(m):
        key = m.group(1)
        if key == "KEY":  # literal placeholder mentioned in prose
            return m.group(0)
        if key == "PROJECT_URL":
            return project_url
        if key not in issues:
            missing.add(key)
            return key
        n = issues[key]["number"]
        return f"[#{n}](https://github.com/{OWNER}/{REPO}/issues/{n})"

    for src in sorted((ROOT / "docs-src").glob("*.md")):
        text = re.sub(r"\{\{([A-Z0-9_-]+)\}\}", link, src.read_text(encoding="utf-8"))
        (ROOT / src.name).write_text(text, encoding="utf-8")
        print("rendered", src.name)
    if missing:
        raise SystemExit(f"unknown keys: {sorted(missing)}")


if __name__ == "__main__":
    main()
