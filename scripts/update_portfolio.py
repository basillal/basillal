#!/usr/bin/env python3
"""
Automated GitHub Developer Portfolio Updater for basillal.

Fetches live profile, repository, language, and contribution data from the
GitHub REST and GraphQL APIs, generates dark-themed SVG dashboard cards in
assets/, and updates dynamic sections in README.md.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GITHUB_USERNAME", "basillal")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"
README_PATH = ROOT_DIR / "README.md"

LANG_COLORS = {
    "Java": "#b07219",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "Python": "#3572A5",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Shell": "#89e051",
    "Batchfile": "#C1F12E",
    "C": "#555555",
    "C++": "#f34b7d",
    "Cython": "#fedf5b",
    "PowerShell": "#012456",
}


def github_request(url: str, payload: dict[str, Any] | None = None) -> Any:
    """Perform a GitHub REST or GraphQL API request using stdlib urllib."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-portfolio-updater",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_user_profile() -> dict[str, Any]:
    return github_request(f"https://api.github.com/users/{USERNAME}")


def fetch_repositories() -> list[dict[str, Any]]:
    repos: list[dict[str, Any]] = []
    page = 1
    while True:
        batch = github_request(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated&page={page}"
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def fetch_language_totals(repos: list[dict[str, Any]]) -> list[tuple[str, int]]:
    totals: dict[str, int] = {}
    excluded = {"Cython", "Batchfile", "PowerShell", "XSLT", "Fortran", "Meson", "Smarty", "Nushell", "Go Template"}
    for repo in repos:
        if repo.get("fork"):
            continue
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            langs = github_request(lang_url)
        except urllib.error.URLError:
            continue
        for lang, size in langs.items():
            if lang in excluded:
                continue
            totals[lang] = totals.get(lang, 0) + int(size)
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)


def fetch_graphql_contributions() -> dict[str, Any] | None:
    if not TOKEN:
        return None
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          totalRepositoryContributions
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
    try:
        res = github_request(
            "https://api.github.com/graphql",
            payload={"query": query, "variables": {"login": USERNAME}},
        )
        return res.get("data", {}).get("user", {}).get("contributionsCollection")
    except Exception:
        return None


def fetch_public_events() -> list[dict[str, Any]]:
    try:
        return github_request(f"https://api.github.com/users/{USERNAME}/events/public?per_page=30")
    except Exception:
        return []


def render_stats_svg(
    profile: dict[str, Any],
    repos: list[dict[str, Any]],
    contributions: dict[str, Any] | None,
) -> str:
    non_fork_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in non_fork_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in non_fork_repos)
    public_repos = int(profile.get("public_repos", len(repos)))
    followers = int(profile.get("followers", 0))
    following = int(profile.get("following", 0))
    created_year = (profile.get("created_at") or "2022")[:4]

    if contributions:
        cal = contributions.get("contributionCalendar", {})
        total_contribs = cal.get("totalContributions", 0)
        commits = contributions.get("totalCommitContributions", 0)
        prs = contributions.get("totalPullRequestContributions", 0)
        metric_4_label = "Contributions (1Y)"
        metric_4_val = f"{total_contribs:,}"
        metric_5_label = "Commits / PRs (1Y)"
        metric_5_val = f"{commits:,} / {prs:,}"
    else:
        metric_4_label = "Total Forks"
        metric_4_val = f"{total_forks:,}"
        metric_5_label = "Active Since"
        metric_5_val = created_year

    rows = [
        ("Public Repositories", f"{public_repos:,}"),
        ("Total Stars Earned", f"{total_stars:,}"),
        ("Followers / Following", f"{followers:,} / {following:,}"),
        (metric_4_label, metric_4_val),
        (metric_5_label, metric_5_val),
    ]

    row_svg = []
    for idx, (label, val) in enumerate(rows):
        y = 74 + idx * 28
        row_svg.append(
            f'<text x="24" y="{y}" fill="#8b949e" font-size="13" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(label)}</text>'
            f'<text x="436" y="{y}" text-anchor="end" fill="#e6edf3" font-size="13.5" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(val)}</text>'
        )

    updated_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    return f"""<svg width="460" height="220" viewBox="0 0 460 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Statistics for {html.escape(USERNAME)}">
  <rect x="0.5" y="0.5" width="459" height="219" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="24" y="36" fill="#58a6ff" font-size="16" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">GitHub Overview — @{html.escape(USERNAME)}</text>
  <line x1="24" y1="48" x2="436" y2="48" stroke="#21262d" stroke-width="1"/>
  {''.join(row_svg)}
  <text x="24" y="206" fill="#6e7681" font-size="10.5" font-family="Segoe UI, Ubuntu, sans-serif">Auto-synced via GitHub API · {updated_str}</text>
</svg>
"""


def render_languages_svg(lang_totals: list[tuple[str, int]]) -> str:
    top = lang_totals[:6]
    total_bytes = sum(size for _, size in top) or 1

    bar_x = 24.0
    bar_width = 412.0
    bar_segments = []
    legend_items = []

    for idx, (lang, size) in enumerate(top):
        pct = (size / total_bytes) * 100
        seg_w = max((size / total_bytes) * bar_width, 2.0)
        color = LANG_COLORS.get(lang, "#8b949e")
        bar_segments.append(
            f'<rect x="{bar_x:.2f}" y="64" width="{seg_w:.2f}" height="10" fill="{color}"/>'
        )
        bar_x += seg_w

        col = idx % 2
        row = idx // 2
        lx = 24 + col * 212
        ly = 104 + row * 32
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="#e6edf3" font-size="13" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(lang)}</text>'
            f'<text x="{lx + 190}" y="{ly}" text-anchor="end" fill="#8b949e" font-size="12.5" font-family="Segoe UI, Ubuntu, sans-serif">{pct:.1f}%</text>'
        )

    return f"""<svg width="460" height="220" viewBox="0 0 460 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Top Programming Languages for {html.escape(USERNAME)}">
  <rect x="0.5" y="0.5" width="459" height="219" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="24" y="36" fill="#58a6ff" font-size="16" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">Most Used Languages</text>
  <line x1="24" y1="48" x2="436" y2="48" stroke="#21262d" stroke-width="1"/>
  <clipPath id="lang-bar-clip">
    <rect x="24" y="64" width="412" height="10" rx="5"/>
  </clipPath>
  <g clip-path="url(#lang-bar-clip)">
    {''.join(bar_segments)}
  </g>
  {''.join(legend_items)}
  <text x="24" y="206" fill="#6e7681" font-size="10.5" font-family="Segoe UI, Ubuntu, sans-serif">Calculated across non-fork public repositories</text>
</svg>
"""


def render_activity_svg(
    contributions: dict[str, Any] | None,
    events: list[dict[str, Any]],
) -> str:
    days: list[tuple[str, int]] = []
    subtitle = "Last 30 days contribution activity"

    if contributions:
        cal = contributions.get("contributionCalendar", {})
        all_days = [
            (d["date"], int(d["contributionCount"]))
            for w in cal.get("weeks", [])
            for d in w.get("contributionDays", [])
        ]
        days = all_days[-30:]
    else:
        today = dt.date.today()
        counts: dict[str, int] = {}
        for ev in events:
            day = (ev.get("created_at") or "")[:10]
            if day:
                counts[day] = counts.get(day, 0) + 1
        days = [
            ((today - dt.timedelta(days=i)).isoformat(), counts.get((today - dt.timedelta(days=i)).isoformat(), 0))
            for i in range(29, -1, -1)
        ]
        subtitle = "Recent 30-day public event activity"

    max_count = max((c for _, c in days), default=1) or 1
    chart_left = 32
    chart_bottom = 172
    chart_height = 92
    step = 28.5
    bar_w = 18

    bars = []
    points = []
    for idx, (date_str, count) in enumerate(days):
        x = chart_left + idx * step
        h = max((count / max_count) * chart_height, 3.0) if count > 0 else 2.0
        y = chart_bottom - h
        color = "#39d353" if count >= max(3, max_count * 0.6) else ("#26a641" if count > 0 else "#21262d")
        bars.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w}" height="{h:.1f}" rx="3" fill="{color}">'
            f'<title>{html.escape(date_str)}: {count}</title></rect>'
        )
        points.append(f"{x + bar_w / 2:.1f},{y:.1f}")

    start_label = days[0][0] if days else ""
    end_label = days[-1][0] if days else ""
    total_window = sum(c for _, c in days)

    return f"""<svg width="936" height="220" viewBox="0 0 936 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Contribution Activity Graph for {html.escape(USERNAME)}">
  <rect x="0.5" y="0.5" width="935" height="219" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="28" y="36" fill="#58a6ff" font-size="16" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">Contribution Activity</text>
  <text x="908" y="36" text-anchor="end" fill="#8b949e" font-size="12.5" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(subtitle)} · Total: {total_window}</text>
  <line x1="28" y1="50" x2="908" y2="50" stroke="#21262d" stroke-width="1"/>
  <line x1="28" y1="{chart_bottom}" x2="908" y2="{chart_bottom}" stroke="#21262d" stroke-width="1"/>
  {''.join(bars)}
  <polyline fill="none" stroke="#58a6ff" stroke-width="1.5" stroke-opacity="0.55" points="{' '.join(points)}"/>
  <text x="28" y="198" fill="#6e7681" font-size="11" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(start_label)}</text>
  <text x="908" y="198" text-anchor="end" fill="#6e7681" font-size="11" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(end_label)}</text>
</svg>
"""


def build_recent_activity_markdown(repos: list[dict[str, Any]]) -> str:
    non_fork = [r for r in repos if not r.get("fork") and r.get("name") != USERNAME]
    latest = sorted(non_fork, key=lambda r: r.get("pushed_at") or "", reverse=True)[:5]

    lines = [
        "| Repository | Primary Language | Stars | Last Updated |",
        "| :--- | :--- | :---: | :---: |",
    ]
    for r in latest:
        name = r.get("name", "")
        url = r.get("html_url", "")
        lang = r.get("language") or "—"
        stars = r.get("stargazers_count", 0)
        pushed = (r.get("pushed_at") or r.get("updated_at") or "")[:10]
        lines.append(f"| [{name}]({url}) | `{lang}` | {stars} | {pushed} |")
    return "\n".join(lines)


def replace_section(content: str, marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(<!-- {marker}:START -->)(.*?)(<!-- {marker}:END -->)",
        flags=re.DOTALL,
    )
    if not pattern.search(content):
        return content
    return pattern.sub(rf"\1\n{replacement}\n\3", content, count=1)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    profile = fetch_user_profile()
    repos = fetch_repositories()
    lang_totals = fetch_language_totals(repos)
    contributions = fetch_graphql_contributions()
    events = fetch_public_events()

    (ASSETS_DIR / "github-stats.svg").write_text(
        render_stats_svg(profile, repos, contributions), encoding="utf-8"
    )
    (ASSETS_DIR / "top-languages.svg").write_text(
        render_languages_svg(lang_totals), encoding="utf-8"
    )
    (ASSETS_DIR / "contribution-graph.svg").write_text(
        render_activity_svg(contributions, events), encoding="utf-8"
    )

    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        recent_md = build_recent_activity_markdown(repos)
        updated_readme = replace_section(readme, "RECENT_ACTIVITY", recent_md)
        if updated_readme != readme:
            README_PATH.write_text(updated_readme, encoding="utf-8")


if __name__ == "__main__":
    main()

