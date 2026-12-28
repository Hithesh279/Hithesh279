#!/usr/bin/env python3
"""Refresh live selectable Markdown metrics inside README.md AND assets/metrics-grid.svg.

Zero third-party badge services, zero animations. Runs live in GitHub Actions with
GITHUB_TOKEN (GraphQL) or offline with --from-json.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import pathlib
import re
import sys
import urllib.request
from typing import Any

CREAM = "#FFF8EE"
CARD = "#FFFCF7"
WHITE = "#FFFFFF"
INK = "#1A1714"
MUTED = "#655E56"
SUBTLE = "#8A8177"
CORAL = "#DE6236"
BLUE = "#2F75C4"
GREEN = "#2E7D5B"
AMBER = "#D99326"

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'Fira Code', Menlo, Consolas, monospace"

METRICS_START = "<!-- METRICS:START -->"
METRICS_END = "<!-- METRICS:END -->"


def api_request(url: str, token: str, payload: dict[str, Any]) -> Any:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "User-Agent": "Hithesh279-Profile-Metrics",
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_streaks(days: list[dict[str, Any]]) -> tuple[int, int]:
    if not days:
        return 0, 0
    longest = run = 0
    for d in days:
        if d.get("contributionCount", 0) > 0:
            run += 1
            longest = max(longest, run)
        else:
            run = 0
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx].get("contributionCount", 0) == 0:
        idx -= 1
    while idx >= 0 and days[idx].get("contributionCount", 0) > 0:
        current += 1
        idx -= 1
    return current, longest


def fetch_live_data(username: str, token: str) -> dict[str, Any]:
    gql = """
    query($login: String!) {
      user(login: $login) {
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes {
            name
            stargazerCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name } }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount } }
          }
        }
      }
    }
    """
    res = api_request("https://api.github.com/graphql", token, {"query": gql, "variables": {"login": username}})
    if "errors" in res:
        raise RuntimeError(f"GraphQL error: {res['errors']}")
    user = res["data"]["user"]
    repos = user["repositories"]["nodes"]
    stars = sum(r.get("stargazerCount", 0) for r in repos)

    lang_bytes: dict[str, int] = {}
    for repo in repos:
        if repo.get("name", "").lower() == username.lower():
            continue
        for edge in repo.get("languages", {}).get("edges", []):
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    days = sorted((d for w in cal["weeks"] for d in w["contributionDays"]), key=lambda d: d["date"])
    current_streak, longest_streak = compute_streaks(days)
    now = dt.datetime.now(dt.timezone.utc)
    month_prefix = now.strftime("%Y-%m")
    month_contrib = sum(d["contributionCount"] for d in days if d["date"].startswith(month_prefix))

    return {
        "username": username,
        "public_repos": user["repositories"]["totalCount"],
        "total_contributions_year": cal["totalContributions"],
        "total_prs_year": cc["totalPullRequestContributions"],
        "total_stars": stars,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "month_label": now.strftime("%b %Y"),
        "month_contributions": month_contrib,
        "live_deployments": 2,
        "languages": lang_bytes,
        "updated_at": now.strftime("%Y-%m-%d"),
    }


def fmt_bytes(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M bytes"
    if n >= 1_000:
        return f"{n / 1_000:.0f}K bytes"
    return f"{n} bytes"


def bar_text(pct: float, width: int = 18) -> str:
    filled = max(1 if pct > 0 else 0, round((pct / 100.0) * width))
    return "█" * filled + "░" * max(width - filled, 0)


def build_markdown_block(data: dict[str, Any]) -> str:
    updated = str(data.get("updated_at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")))
    public_repos = int(data.get("public_repos", 0))
    code_repos = max(public_repos - 1, 0)
    contrib_1y = int(data.get("total_contributions_year", 0))
    month_contrib = int(data.get("month_contributions", 0))
    month_label = str(data.get("month_label", "This Month"))
    curr_streak = int(data.get("current_streak", 0))
    best_streak = int(data.get("longest_streak", 0))
    stars = int(data.get("total_stars", 0))
    prs = int(data.get("total_prs_year", 0))
    live_apps = int(data.get("live_deployments", 2))

    raw_langs = {k: int(v) for k, v in data.get("languages", {}).items() if int(v) > 0}
    total_bytes = sum(raw_langs.values()) or 1
    top_langs = sorted(raw_langs.items(), key=lambda kv: -kv[1])[:5]

    fourth_header = "Stars Earned" if stars >= 5 else "Live Shipped"
    fourth_val = f"**{stars}**" if stars >= 5 else f"**{live_apps} + `.exe`**"
    fourth_sub = f"{prs} PRs (1Y)" if stars >= 5 else "Cloudflare · Vercel · Win"

    lang_rows = []
    for lang, size in top_langs:
        pct = (size / total_bytes) * 100
        label = "Jupyter Notebook" if lang == "Jupyter Notebook" else lang
        lang_rows.append(f"| **{label}** | `{bar_text(pct)}` | **{pct:.1f}%** | `{fmt_bytes(size)}` |")

    return "\n".join(
        [
            METRICS_START,
            f"| Contributions (1Y) | Activity ({month_label}) | Public Repositories | {fourth_header} |",
            "|:---:|:---:|:---:|:---:|",
            f"| **{contrib_1y}** | **{month_contrib}** | **{public_repos}** | {fourth_val} |",
            f"| `streak {curr_streak}d · best {best_streak}d` | `commits & pushes` | `{code_repos} code · 1 profile` | `{fourth_sub}` |",
            "",
            "| Language | Share Bar | Share | Code Volume |",
            "|:---|:---|---:|---:|",
            *lang_rows,
            "",
            f"*Auto-refreshed daily from GitHub GraphQL · Last updated `{updated}`*",
            METRICS_END,
        ]
    )


def build_svg(data: dict[str, Any]) -> str:
    esc = html.escape
    updated = esc(str(data.get("updated_at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"))))
    public_repos = int(data.get("public_repos", 0))
    contrib_1y = int(data.get("total_contributions_year", 0))
    month_contrib = int(data.get("month_contributions", 0))
    month_label = str(data.get("month_label", "This Month"))
    best_streak = int(data.get("longest_streak", 0))
    curr_streak = int(data.get("current_streak", 0))
    stars = int(data.get("total_stars", 0))
    prs = int(data.get("total_prs_year", 0))
    live_apps = int(data.get("live_deployments", 2))

    raw_langs = {k: int(v) for k, v in data.get("languages", {}).items() if int(v) > 0}
    total_bytes = sum(raw_langs.values()) or 1
    top_langs = sorted(raw_langs.items(), key=lambda kv: -kv[1])[:4]

    tiles: list[tuple[str, str, str, str]] = [
        ("Contributions (1Y)", f"{contrib_1y}", f"streak {curr_streak}d · best {best_streak}d", CORAL),
        (f"Activity ({month_label})", f"{month_contrib}", "commits & pushes", BLUE),
        ("Public Repositories", f"{public_repos}", f"{max(public_repos - 1, 0)} code · 1 profile", INK),
        (
            "Stars Earned" if stars >= 5 else "Live Shipped",
            f"{stars}" if stars >= 5 else f"{live_apps} + .exe",
            f"{prs} PRs in past year" if stars >= 5 else "Cloudflare · Vercel · Win",
            GREEN,
        ),
    ]
    lang_dots = [BLUE, AMBER, CORAL, GREEN]
    for idx, (lang, size) in enumerate(top_langs):
        pct = (size / total_bytes) * 100
        short = "Notebooks" if lang == "Jupyter Notebook" else lang
        tiles.append((f"{short} share", f"{pct:.1f}%", fmt_bytes(size), lang_dots[idx % 4]))

    tile_parts = []
    tw, th, gap_x, gap_y = 258, 92, 14, 14
    for idx, (label, val, sub, dot) in enumerate(tiles[:8]):
        col = idx % 4
        row = idx // 4
        tx = 24 + col * (tw + gap_x)
        ty = 64 + row * (th + gap_y)
        tile_parts.append(
            f'<rect x="{tx + 2.5}" y="{ty + 2.5}" width="{tw}" height="{th}" rx="13" fill="{INK}"/>'
            f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="13" fill="{CARD}" stroke="{INK}" stroke-width="1.6"/>'
            f'<circle cx="{tx + 21}" cy="{ty + 24}" r="4" fill="{dot}"/>'
            f'<text x="{tx + 32}" y="{ty + 28}" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{MUTED}">{esc(label)}</text>'
            f'<text x="{tx + 17}" y="{ty + 62}" font-family="{SANS}" font-size="27" font-weight="800" fill="{INK}">{esc(val)}</text>'
            f'<text x="{tx + 17}" y="{ty + 80}" font-family="{MONO}" font-size="10.4" fill="{SUBTLE}">{esc(sub)}</text>'
        )

    pill_text = f"Updated {updated} · self-hosted"
    pill_w = max(232, int(len(pill_text) * 7.6 + 34))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1122 288" width="1122" height="288" role="img" aria-label="Key GitHub metrics for Hithesh279">
  <rect x="0.5" y="0.5" width="1121" height="287" rx="18" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>
  <text x="26" y="40" font-family="{SANS}" font-size="22" font-weight="800" letter-spacing="-0.3" fill="{INK}">Key metrics</text>
  <rect x="{1096 - pill_w}" y="18" width="{pill_w}" height="28" rx="14" fill="{WHITE}" stroke="{INK}" stroke-width="1.4"/>
  <text x="{1096 - pill_w / 2:.1f}" y="36" text-anchor="middle" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{MUTED}">{esc(pill_text)}</text>
  {"".join(tile_parts)}
</svg>
"""


def update_readme_metrics(readme_path: pathlib.Path, block: str) -> None:
    content = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(METRICS_START) + r".*?" + re.escape(METRICS_END), re.S)
    if not pattern.search(content):
        raise RuntimeError(f"Could not find {METRICS_START} ... {METRICS_END} markers in {readme_path}")
    updated = pattern.sub(block, content, count=1)
    readme_path.write_text(updated, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh README Markdown metrics and metrics-grid.svg")
    parser.add_argument("--username", default="Hithesh279")
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--readme", default="README.md")
    parser.add_argument("--from-json", default="", help="Optional seeded JSON input for offline rendering")
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.from_json:
        data = json.loads(pathlib.Path(args.from_json).read_text(encoding="utf-8-sig"))
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            print("ERROR: GITHUB_TOKEN required (or pass --from-json).", file=sys.stderr)
            return 1
        data = fetch_live_data(args.username, token)

    svg_path = out_dir / "metrics-grid.svg"
    svg_path.write_text(build_svg(data), encoding="utf-8", newline="\n")
    print(f"Wrote {svg_path}")

    readme_path = pathlib.Path(args.readme)
    if readme_path.exists():
        update_readme_metrics(readme_path, build_markdown_block(data))
        print(f"Updated {readme_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
