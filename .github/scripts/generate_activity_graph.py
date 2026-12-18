#!/usr/bin/env python3
"""Generate dark and light 90-day GitHub contribution activity graph SVGs."""

from __future__ import annotations

import datetime as dt
import html
import json
import math
import os
import sys
import urllib.error
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "ben-bacs")
OUT_DIR = os.environ.get("OUT_DIR", "dist")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "header": "#161b22",
        "border": "#30363d",
        "grid": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "line": "#58a6ff",
        "area_top": "#58a6ff",
        "area_top_opacity": "0.32",
        "area_bot_opacity": "0.02",
        "peak": "#7ee787",
        "seg_commits": "#58a6ff",
        "seg_prs": "#bc8cff",
        "seg_issues": "#d29922",
        "seg_private": "#7ee787",
        "track": "#21262d",
    },
    "light": {
        "bg": "#ffffff",
        "header": "#f6f8fa",
        "border": "#d0d7de",
        "grid": "#eaeef2",
        "text": "#1f2328",
        "muted": "#57606a",
        "line": "#0969da",
        "area_top": "#0969da",
        "area_top_opacity": "0.24",
        "area_bot_opacity": "0.02",
        "peak": "#1a7f37",
        "seg_commits": "#0969da",
        "seg_prs": "#8250df",
        "seg_issues": "#9a6700",
        "seg_private": "#1a7f37",
        "track": "#eaeef2",
    },
}


def fallback_data() -> dict:
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [
        {"date": (today - dt.timedelta(days=i)).isoformat(), "contributionCount": 0}
        for i in range(89, -1, -1)
    ]
    return {
        "commits": 0,
        "prs": 0,
        "issues": 0,
        "private": 0,
        "total_year": 0,
        "days": days,
    }


def fetch_activity() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print(
            "GITHUB_TOKEN not set; using zero-baseline fallback for local test.",
            file=sys.stderr,
        )
        return fallback_data()

    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode(
        "utf-8"
    )
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "ben-bacs-profile-generator",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"GraphQL request failed: {exc}", file=sys.stderr)
        sys.exit(1)

    if body.get("errors"):
        print(f"GraphQL errors: {body['errors']}", file=sys.stderr)
        sys.exit(1)

    col = (
        body.get("data", {})
        .get("user", {})
        .get("contributionsCollection", {})
    )
    cal = col.get("contributionCalendar", {})
    all_days = []
    for week in cal.get("weeks", []):
        for day in week.get("contributionDays", []):
            all_days.append(
                {
                    "date": str(day.get("date", "")),
                    "contributionCount": int(day.get("contributionCount", 0)),
                }
            )
    days_90 = all_days[-90:] if all_days else fallback_data()["days"]

    return {
        "commits": int(col.get("totalCommitContributions", 0)),
        "prs": int(col.get("totalPullRequestContributions", 0)),
        "issues": int(col.get("totalIssueContributions", 0)),
        "private": int(col.get("restrictedContributionsCount", 0)),
        "total_year": int(cal.get("totalContributions", 0)),
        "days": days_90,
    }


def smooth_curve_path(points: list[tuple[float, float]]) -> str:
    if not points:
        return ""
    if len(points) == 1:
        return f"M {points[0][0]:.2f},{points[0][1]:.2f}"
    parts = [f"M {points[0][0]:.2f},{points[0][1]:.2f}"]
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        mid_x = (x1 + x2) / 2.0
        parts.append(
            f"C {mid_x:.2f},{y1:.2f} {mid_x:.2f},{y2:.2f} {x2:.2f},{y2:.2f}"
        )
    return " ".join(parts)


def render_svg(theme_name: str, data: dict) -> str:
    t = THEMES[theme_name]
    days = data["days"]
    counts = [d["contributionCount"] for d in days]
    total_90 = sum(counts)
    active_days = sum(1 for c in counts if c > 0)

    peak_idx = 0
    peak_count = 0
    for idx, c in enumerate(counts):
        if c >= peak_count:
            peak_count = c
            peak_idx = idx
    peak_date = days[peak_idx]["date"][5:] if days and days[peak_idx]["date"] else "--"

    plot_left = 54.0
    plot_right = 834.0
    plot_top = 60.0
    plot_bottom = 186.0
    plot_w = plot_right - plot_left
    plot_h = plot_bottom - plot_top

    y_max = max(4, int(math.ceil(peak_count / 2.0) * 2))
    y_mid = y_max // 2

    n = len(days)
    points: list[tuple[float, float]] = []
    for idx, count in enumerate(counts):
        x = plot_left + (plot_w * idx / max(1, n - 1))
        y = plot_bottom - (plot_h * count / y_max)
        points.append((x, y))

    line_d = smooth_curve_path(points)
    area_d = (
        f"{line_d} L {points[-1][0]:.2f},{plot_bottom:.2f} "
        f"L {points[0][0]:.2f},{plot_bottom:.2f} Z"
    )
    peak_x, peak_y = points[peak_idx]

    start_date = days[0]["date"] if days else ""
    mid_date = days[len(days) // 2]["date"] if days else ""
    end_date = days[-1]["date"] if days else ""

    grid_svg = []
    for val, y in ((0, plot_bottom), (y_mid, plot_top + plot_h / 2.0), (y_max, plot_top)):
        dash = "" if val == 0 else ' stroke-dasharray="4 4"'
        grid_svg.append(
            f'  <line x1="{plot_left:.0f}" y1="{y:.1f}" x2="{plot_right:.0f}" y2="{y:.1f}" stroke="{t["grid"]}" stroke-width="1"{dash} />'
        )
        grid_svg.append(
            f'  <text x="{plot_left - 10:.0f}" y="{y + 4:.1f}" text-anchor="end" fill="{t["muted"]}" class="axis">{val}</text>'
        )

    # Contribution breakdown bar
    segments = [
        ("Commits", data["commits"], t["seg_commits"]),
        ("PRs", data["prs"], t["seg_prs"]),
        ("Issues", data["issues"], t["seg_issues"]),
    ]
    if data["private"] > 0:
        segments.append(("Private", data["private"], t["seg_private"]))

    bar_x = 24.0
    bar_y = 224.0
    bar_w = 810.0
    bar_h = 10.0
    seg_total = sum(v for _, v, _ in segments)

    seg_svg = [
        f'  <rect x="{bar_x:.0f}" y="{bar_y:.0f}" width="{bar_w:.0f}" height="{bar_h:.0f}" rx="5" fill="{t["track"]}" />'
    ]
    if seg_total > 0:
        clip_id = f"barClip-{theme_name}"
        seg_svg.append(
            f'  <defs><clipPath id="{clip_id}"><rect x="{bar_x:.0f}" y="{bar_y:.0f}" width="{bar_w:.0f}" height="{bar_h:.0f}" rx="5" /></clipPath></defs>'
        )
        seg_svg.append(f'  <g clip-path="url(#{clip_id})">')
        cursor = bar_x
        for label, val, color in segments:
            if val <= 0:
                continue
            w = bar_w * (val / seg_total)
            seg_svg.append(
                f'    <rect x="{cursor:.2f}" y="{bar_y:.0f}" width="{max(w, 2.0):.2f}" height="{bar_h:.0f}" fill="{color}" />'
            )
            cursor += w
        seg_svg.append("  </g>")

    legend_svg = []
    lx = 24.0
    for label, val, color in segments:
        txt = f"{label}: {val}"
        legend_svg.append(
            f'  <rect x="{lx:.0f}" y="248" width="9" height="9" rx="2" fill="{color}" />'
        )
        legend_svg.append(
            f'  <text x="{lx + 15:.0f}" y="256.5" fill="{t["muted"]}" class="axis">{html.escape(txt)}</text>'
        )
        lx += 36.0 + len(txt) * 7.1

    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    summary = (
        f"{total_90} (90d) · {active_days} active days · "
        f"Peak {peak_count} ({peak_date}) · {data['total_year']} (12m)"
    )

    grad_id = f"areaGrad-{theme_name}"
    peak_marker = ""
    if peak_count > 0:
        peak_marker = (
            f'  <circle cx="{peak_x:.2f}" cy="{peak_y:.2f}" r="4.5" '
            f'fill="{t["peak"]}" stroke="{t["bg"]}" stroke-width="1.5" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="280" viewBox="0 0 860 280" role="img" aria-label="ben-bacs 90-day contribution activity graph">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t["area_top"]}" stop-opacity="{t["area_top_opacity"]}" />
      <stop offset="100%" stop-color="{t["area_top"]}" stop-opacity="{t["area_bot_opacity"]}" />
    </linearGradient>
  </defs>
  <style>
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
    }}
    .title {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 12px;
      font-weight: 700;
    }}
    .axis {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 11px;
    }}
  </style>

  <!-- Outer Card -->
  <rect x="1" y="1" width="858" height="278" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5" />
  <path d="M 1 11 A 10 10 0 0 1 11 1 L 849 1 A 10 10 0 0 1 859 11 L 859 38 L 1 38 Z" fill="{t["header"]}" />
  <line x1="1" y1="38" x2="859" y2="38" stroke="{t["border"]}" stroke-width="1" />

  <!-- Header -->
  <text x="24" y="24" fill="{t["text"]}" class="title">CONTRIBUTION ACTIVITY // LAST 90 DAYS</text>
  <text x="836" y="24" text-anchor="end" fill="{t["muted"]}" class="axis">{html.escape(summary)}</text>

  <!-- Gridlines & Y-Axis -->
{chr(10).join(grid_svg)}

  <!-- Area & Line -->
  <path d="{area_d}" fill="url(#{grad_id})" />
  <path d="{line_d}" fill="none" stroke="{t["line"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
{peak_marker}

  <!-- X-Axis Labels -->
  <text x="{plot_left:.0f}" y="206" text-anchor="start" fill="{t["muted"]}" class="axis">{html.escape(start_date)}</text>
  <text x="{(plot_left + plot_right) / 2:.0f}" y="206" text-anchor="middle" fill="{t["muted"]}" class="axis">{html.escape(mid_date)}</text>
  <text x="{plot_right:.0f}" y="206" text-anchor="end" fill="{t["muted"]}" class="axis">{html.escape(end_date)}</text>

  <!-- Breakdown Bar -->
{chr(10).join(seg_svg)}

  <!-- Legend & Timestamp -->
{chr(10).join(legend_svg)}
  <text x="834" y="256.5" text-anchor="end" fill="{t["muted"]}" class="axis">Updated {updated} UTC</text>
</svg>
"""


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    data = fetch_activity()
    for theme in ("dark", "light"):
        path = os.path.join(OUT_DIR, f"activity-graph-{theme}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render_svg(theme, data))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
