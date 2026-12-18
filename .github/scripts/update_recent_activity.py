#!/usr/bin/env python3
"""Update the Recent Public Activity block inside README.md."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "ben-bacs")
README_PATH = os.environ.get("README_PATH", "README.md")
START_MARKER = "<!-- RECENT-ACTIVITY:START -->"
END_MARKER = "<!-- RECENT-ACTIVITY:END -->"
MAX_ITEMS = 5


def fetch_json(url: str, token: str | None) -> list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ben-bacs-profile-generator",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data if isinstance(data, list) else []


def short_text(text: str, limit: int = 58) -> str:
    clean = " ".join(text.split())
    if len(clean) > limit:
        return clean[: limit - 3].rstrip() + "..."
    return clean


def build_items() -> list[str]:
    token = os.environ.get("GITHUB_TOKEN")
    self_repo = f"{USERNAME}/{USERNAME}".lower()
    items: list[str] = []
    seen_push_day: set[tuple[str, str]] = set()
    seen_repos: set[str] = set()

    try:
        events = fetch_json(
            f"https://api.github.com/users/{USERNAME}/events/public?per_page=50",
            token,
        )
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Warning: failed to fetch events: {exc}", file=sys.stderr)
        events = []

    for ev in events:
        if len(items) >= MAX_ITEMS:
            break
        ev_type = ev.get("type", "")
        date = str(ev.get("created_at", ""))[:10]
        repo_name = str(ev.get("repo", {}).get("name", ""))
        if not repo_name or repo_name.lower() == self_repo:
            continue
        payload = ev.get("payload", {}) or {}
        repo_url = f"https://github.com/{repo_name}"

        if ev_type == "PullRequestEvent":
            pr = payload.get("pull_request", {}) or {}
            action = str(payload.get("action", "updated"))
            if action == "closed" and pr.get("merged"):
                action = "merged"
            num = pr.get("number")
            title = short_text(str(pr.get("title", "")))
            url = str(pr.get("html_url", repo_url))
            if num:
                items.append(
                    f"- `{date}` — {action.capitalize()} PR [{repo_name}#{num}]({url}): {title}"
                )
                seen_repos.add(repo_name.lower())
        elif ev_type == "IssuesEvent":
            issue = payload.get("issue", {}) or {}
            action = str(payload.get("action", "updated"))
            num = issue.get("number")
            title = short_text(str(issue.get("title", "")))
            url = str(issue.get("html_url", repo_url))
            if num:
                items.append(
                    f"- `{date}` — {action.capitalize()} issue [{repo_name}#{num}]({url}): {title}"
                )
                seen_repos.add(repo_name.lower())
        elif ev_type == "ReleaseEvent":
            rel = payload.get("release", {}) or {}
            tag = str(rel.get("tag_name", "release"))
            url = str(rel.get("html_url", repo_url))
            items.append(
                f"- `{date}` — Published release [{repo_name} `{tag}`]({url})"
            )
            seen_repos.add(repo_name.lower())
        elif ev_type == "CreateEvent":
            ref_type = str(payload.get("ref_type", ""))
            ref = str(payload.get("ref") or "")
            if ref_type == "repository":
                items.append(
                    f"- `{date}` — Created repository [{repo_name}]({repo_url})"
                )
                seen_repos.add(repo_name.lower())
            elif ref_type == "tag" and ref:
                items.append(
                    f"- `{date}` — Tagged `{ref}` in [{repo_name}]({repo_url})"
                )
                seen_repos.add(repo_name.lower())
        elif ev_type == "PushEvent":
            key = (repo_name.lower(), date)
            if key in seen_push_day:
                continue
            seen_push_day.add(key)
            items.append(f"- `{date}` — Pushed commits to [{repo_name}]({repo_url})")
            seen_repos.add(repo_name.lower())
        elif ev_type == "WatchEvent":
            items.append(f"- `{date}` — Starred [{repo_name}]({repo_url})")
            seen_repos.add(repo_name.lower())

    if len(items) < MAX_ITEMS:
        try:
            repos = fetch_json(
                f"https://api.github.com/users/{USERNAME}/repos?per_page=30&sort=pushed",
                token,
            )
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"Warning: failed to fetch repos: {exc}", file=sys.stderr)
            repos = []
        for repo in repos:
            if len(items) >= MAX_ITEMS:
                break
            if repo.get("fork"):
                continue
            full_name = str(repo.get("full_name", ""))
            if (
                not full_name
                or full_name.lower() == self_repo
                or full_name.lower() in seen_repos
            ):
                continue
            pushed = str(repo.get("pushed_at", ""))[:10]
            url = str(repo.get("html_url", f"https://github.com/{full_name}"))
            items.append(f"- `{pushed}` — Updated repository [{full_name}]({url})")
            seen_repos.add(full_name.lower())

    if not items:
        items.append("- No recent public events available yet.")
    return items


def main() -> None:
    if not os.path.exists(README_PATH):
        print(f"Error: {README_PATH} not found.", file=sys.stderr)
        sys.exit(1)

    with open(README_PATH, "r", encoding="utf-8") as fh:
        content = fh.read()

    if START_MARKER not in content or END_MARKER not in content:
        print(
            f"Error: markers {START_MARKER} / {END_MARKER} not found in {README_PATH}.",
            file=sys.stderr,
        )
        sys.exit(1)

    items = build_items()
    replacement = f"{START_MARKER}\n" + "\n".join(items) + f"\n{END_MARKER}"
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER), re.DOTALL
    )
    updated = pattern.sub(replacement, content, count=1)

    if updated != content:
        with open(README_PATH, "w", encoding="utf-8") as fh:
            fh.write(updated)
        print(f"Updated {README_PATH} with {len(items)} activity items.")
    else:
        print(f"{README_PATH} already up to date ({len(items)} activity items).")


if __name__ == "__main__":
    main()
