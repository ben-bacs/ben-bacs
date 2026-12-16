#!/usr/bin/env python3
"""Generate dark and light neofetch-style GitHub profile terminal SVGs."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "ben-bacs")
OUT_DIR = os.environ.get("OUT_DIR", "dist")


def fetch_json(url: str, token: str | None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ben-bacs-profile-generator",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_profile_stats() -> dict[str, str]:
    token = os.environ.get("GITHUB_TOKEN")
    public_repos = "8"
    total_stars = 0
    latest_repo = "RESONA"
    latest_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    try:
        user = fetch_json(f"https://api.github.com/users/{USERNAME}", token)
        if isinstance(user, dict) and "public_repos" in user:
            public_repos = str(user["public_repos"])
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        pass

    try:
        repos = fetch_json(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed",
            token,
        )
        if isinstance(repos, list):
            own_repos = [r for r in repos if not r.get("fork")]
            total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
            activity_repos = [
                r for r in own_repos if r.get("name", "").lower() != USERNAME.lower()
            ]
            if activity_repos:
                top = activity_repos[0]
                name = str(top.get("name", latest_repo))
                if len(name) > 18:
                    name = name[:15] + "..."
                latest_repo = name
                pushed_at = str(top.get("pushed_at", ""))
                if len(pushed_at) >= 10:
                    latest_date = pushed_at[:10]
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        pass

    return {
        "public_repos": public_repos,
        "total_stars": str(total_stars),
        "latest_repo": latest_repo,
        "latest_date": latest_date,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    }


THEMES = {
    "dark": {
        "bg": "#0d1117",
        "header": "#161b22",
        "border": "#30363d",
        "title": "#8b949e",
        "prompt_user": "#7ee787",
        "prompt_path": "#58a6ff",
        "cmd": "#c9d1d9",
        "ascii": "#58a6ff",
        "ascii_sub": "#8b949e",
        "key": "#58a6ff",
        "val": "#e6edf3",
        "muted": "#8b949e",
        "swatches": [
            "#21262d",
            "#ff7b72",
            "#7ee787",
            "#d29922",
            "#58a6ff",
            "#bc8cff",
            "#39c5cf",
            "#e6edf3",
        ],
    },
    "light": {
        "bg": "#ffffff",
        "header": "#f6f8fa",
        "border": "#d0d7de",
        "title": "#57606a",
        "prompt_user": "#1a7f37",
        "prompt_path": "#0969da",
        "cmd": "#24292f",
        "ascii": "#0969da",
        "ascii_sub": "#57606a",
        "key": "#0969da",
        "val": "#1f2328",
        "muted": "#57606a",
        "swatches": [
            "#24292f",
            "#cf222e",
            "#1a7f37",
            "#9a6700",
            "#0969da",
            "#8250df",
            "#1b7c83",
            "#eaeef2",
        ],
    },
}


def render_svg(theme_name: str, stats: dict[str, str]) -> str:
    t = THEMES[theme_name]
    ascii_lines = [
        ("+--------------------+", t["ascii"]),
        ("|   BEN  //  BACS    |", t["ascii"]),
        ("|   ==============   |", t["ascii"]),
        ("|   WVSU  ·  CICT    |", t["ascii"]),
        ("|   BSIT  -  NIS     |", t["ascii"]),
        ("+--------------------+", t["ascii"]),
        ("  [ RUST | GO | PG ]  ", t["ascii_sub"]),
        ("  [  APPSEC · SYS  ]  ", t["ascii_sub"]),
    ]

    rows = [
        ("User", "Benedict Neil D. Bacud (ben-bacs)"),
        ("Location", "Iloilo City, Philippines"),
        ("Focus", "Backend Systems · Application Security"),
        ("Stack", "Rust · Go · PostgreSQL · TypeScript"),
        ("OSS", "Mealie PR #8984 (Merged) · Cal.com PR #30158"),
        ("Status", "Open for Commissions & Custom Projects"),
        (
            "Activity",
            f"{stats['public_repos']} Public Repos · {stats['total_stars']} Stars · Latest: {stats['latest_repo']} ({stats['latest_date']})",
        ),
    ]

    ascii_svg = []
    for idx, (line, color) in enumerate(ascii_lines):
        y = 100 + idx * 19
        ascii_svg.append(
            f'  <text x="24" y="{y}" fill="{color}" xml:space="preserve">{html.escape(line)}</text>'
        )

    rows_svg = []
    for idx, (key, val) in enumerate(rows):
        y = 100 + idx * 22
        rows_svg.append(
            f'  <text x="250" y="{y}" fill="{t["key"]}" font-weight="700">{html.escape(key)}</text>'
        )
        rows_svg.append(
            f'  <text x="330" y="{y}" fill="{t["val"]}">{html.escape(val)}</text>'
        )

    swatches_svg = []
    for idx, color in enumerate(t["swatches"]):
        x = 250 + idx * 28
        swatches_svg.append(
            f'  <rect x="{x}" y="254" width="22" height="12" rx="2" fill="{color}" />'
        )

    updated = html.escape(stats["updated_utc"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="300" viewBox="0 0 860 300" role="img" aria-label="ben-bacs terminal profile card">
  <style>
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 13px;
    }}
    .title {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 12px;
    }}
    .meta {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 11px;
    }}
  </style>

  <!-- Window Frame -->
  <rect x="1" y="1" width="858" height="298" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5" />
  <path d="M 1 11 A 10 10 0 0 1 11 1 L 849 1 A 10 10 0 0 1 859 11 L 859 36 L 1 36 Z" fill="{t["header"]}" />
  <line x1="1" y1="36" x2="859" y2="36" stroke="{t["border"]}" stroke-width="1" />

  <!-- Window Controls & Title -->
  <circle cx="22" cy="18.5" r="5.5" fill="#ff5f56" />
  <circle cx="40" cy="18.5" r="5.5" fill="#ffbd2e" />
  <circle cx="58" cy="18.5" r="5.5" fill="#27c93f" />
  <text x="430" y="23" text-anchor="middle" fill="{t["title"]}" class="title">ben-bacs@wvsu: ~</text>

  <!-- Prompt -->
  <text x="24" y="64" class="mono">
    <tspan fill="{t["prompt_user"]}" font-weight="700">ben-bacs@wvsu</tspan><tspan fill="{t["muted"]}">:</tspan><tspan fill="{t["prompt_path"]}" font-weight="700">~</tspan><tspan fill="{t["muted"]}">$ </tspan><tspan fill="{t["cmd"]}">neofetch --profile</tspan>
  </text>

  <!-- Left Monogram -->
  <g class="mono">
{chr(10).join(ascii_svg)}
  </g>

  <!-- Vertical Divider -->
  <line x1="226" y1="84" x2="226" y2="270" stroke="{t["border"]}" stroke-width="1" />

  <!-- Right Telemetry -->
  <g class="mono">
{chr(10).join(rows_svg)}
  </g>

  <!-- ANSI Palette Swatches & Sync Date -->
{chr(10).join(swatches_svg)}
  <text x="836" y="264" text-anchor="end" fill="{t["muted"]}" class="meta">Updated {updated} UTC</text>
</svg>
"""


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    stats = get_profile_stats()
    for theme in ("dark", "light"):
        path = os.path.join(OUT_DIR, f"terminal-card-{theme}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render_svg(theme, stats))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
