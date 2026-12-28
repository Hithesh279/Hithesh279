#!/usr/bin/env python3
"""Generate 3 compact warm-cream editorial GitHub Analytics SVGs (zero animations).

Outputs:
  - assets/analytics-overview.svg   (wide summary + monthly activity bar chart)
  - assets/analytics-languages.svg  (code volume by language bytes)
  - assets/analytics-repos.svg      (repository count by primary language)

Runs live in GitHub Actions via GITHUB_TOKEN (GraphQL) or offline with --from-json.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import pathlib
import sys
import urllib.request
from typing import Any

CREAM = "#FFF8EE"
CARD = "#FFFCF7"
WHITE = "#FFFFFF"
PEACH = "#FCEAE3"
SKY = "#E6F1FD"
YELLOW = "#FDE68A"
MINT = "#DCF2E6"
INK = "#1A1714"
MUTED = "#655E56"
SUBTLE = "#8A8177"
CORAL = "#DE6236"
BLUE = "#2F75C4"
GREEN = "#2E7D5B"
AMBER = "#D99326"
PURPLE = "#6F52B8"

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'Fira Code', Menlo, Consolas, monospace"
esc = html.escape

LANG_COLORS = {
    "Python": BLUE,
    "JavaScript": AMBER,
    "HTML": CORAL,
    "Jupyter Notebook": PURPLE,
    "CSS": GREEN,
    "Java": "#B07219",
}


def api_request(url: str, token: str, payload: dict[str, Any]) -> Any:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "User-Agent": "Hithesh279-Profile-Analytics",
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
            primaryLanguage { name }
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name } }
            }
          }
        }
        contributionsCollection {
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

    lang_bytes: dict[str, int] = {}
    repo_langs: dict[str, int] = {}
    for repo in repos:
        if repo.get("name", "").lower() == username.lower():
            continue
        pl = repo.get("primaryLanguage")
        if pl and pl.get("name"):
            pname = pl["name"]
            repo_langs[pname] = repo_langs.get(pname, 0) + 1
        for edge in repo.get("languages", {}).get("edges", []):
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    cal = user["contributionsCollection"]["contributionCalendar"]
    days = sorted((d for w in cal["weeks"] for d in w["contributionDays"]), key=lambda d: d["date"])
    current_streak, longest_streak = compute_streaks(days)

    # Aggregate last 12 calendar months of contribution counts
    now = dt.datetime.now(dt.timezone.utc)
    month_keys: list[str] = []
    y, m = now.year, now.month
    for _ in range(12):
        month_keys.append(f"{y:04d}-{m:02d}")
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    month_keys.reverse()
    counts_by_month = {k: 0 for k in month_keys}
    for d in days:
        mk = d["date"][:7]
        if mk in counts_by_month:
            counts_by_month[mk] += int(d.get("contributionCount", 0))

    monthly = []
    for mk in month_keys:
        label = dt.datetime.strptime(mk + "-01", "%Y-%m-%d").strftime("%b")[0]
        monthly.append({"month": mk, "label": label, "count": counts_by_month[mk]})

    current_mk = now.strftime("%Y-%m")
    return {
        "username": username,
        "public_repos": user["repositories"]["totalCount"],
        "total_contributions_year": cal["totalContributions"],
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "month_label": now.strftime("%b"),
        "month_contributions": counts_by_month.get(current_mk, 0),
        "monthly": monthly,
        "languages": lang_bytes,
        "repo_languages": repo_langs,
        "updated_at": now.strftime("%Y-%m-%d"),
    }


def build_overview_svg(data: dict[str, Any]) -> str:
    contrib_1y = int(data.get("total_contributions_year", 0))
    public_repos = int(data.get("public_repos", 0))
    month_label = esc(str(data.get("month_label", "Dec")))
    month_contrib = int(data.get("month_contributions", 0))
    curr_streak = int(data.get("current_streak", 0))
    best_streak = int(data.get("longest_streak", 0))
    updated = esc(str(data.get("updated_at", "")))
    monthly = list(data.get("monthly", []))[-12:]
    max_cnt = max((int(m.get("count", 0)) for m in monthly), default=1) or 1

    # Right white inset: crisp 12-month rounded bar chart (zero animation)
    bars = []
    chart_x, base_y, max_h, bar_w, step = 418, 152, 82, 20, 30
    for i, m in enumerate(monthly):
        cnt = int(m.get("count", 0))
        lbl = esc(str(m.get("label", "")))
        bx = chart_x + i * step
        if cnt > 0:
            bh = max(8, (cnt / max_cnt) * max_h)
            fill = CORAL if i == len(monthly) - 1 else BLUE
            bars.append(
                f'<rect x="{bx}" y="{base_y - bh:.1f}" width="{bar_w}" height="{bh:.1f}" rx="5" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
            )
        else:
            bars.append(
                f'<rect x="{bx}" y="{base_y - 4}" width="{bar_w}" height="4" rx="2" fill="#EDE5D9"/>'
            )
        bars.append(
            f'<text x="{bx + bar_w / 2:.1f}" y="{base_y + 15}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{MUTED}">{lbl}</text>'
        )

    pill_txt = f"+{month_contrib} in {month_label}"
    pill_w = max(86, int(len(pill_txt) * 6.8 + 20))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 198" width="820" height="198" role="img" aria-label="GitHub activity overview for Hithesh279">
  <rect x="4" y="4" width="812" height="190" rx="16" fill="{INK}"/>
  <rect x="1" y="1" width="812" height="190" rx="16" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>

  <!-- Left peach highlight card (matches reference hero accent block) -->
  <rect x="19" y="19" width="356" height="154" rx="12" fill="{PEACH}" stroke="{INK}" stroke-width="1.6"/>
  <circle cx="37" cy="39" r="4" fill="{CORAL}" stroke="{INK}" stroke-width="0.9"/>
  <text x="48" y="43" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{CORAL}">Contributions (last 12 months)</text>

  <text x="34" y="96" font-family="{SANS}" font-size="46" font-weight="800" fill="{INK}">{contrib_1y}</text>
  <rect x="114" y="68" width="{pill_w}" height="24" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="1.2"/>
  <text x="{114 + pill_w / 2:.1f}" y="84" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="700" fill="{GREEN}">{pill_txt}</text>

  <line x1="34" y1="112" x2="358" y2="112" stroke="#D9C5BC" stroke-width="1"/>
  <text x="34" y="133" font-family="{SANS}" font-size="12" font-weight="700" fill="{INK}">{public_repos} public repos  ·  2 live apps + .exe</text>
  <text x="34" y="153" font-family="{MONO}" font-size="10.4" fill="{MUTED}">streak {curr_streak}d · best {best_streak}d · updated {updated}</text>

  <!-- Right white inset bar chart -->
  <rect x="394" y="19" width="400" height="154" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/>
  <text x="414" y="42" font-family="{SANS}" font-size="12.5" font-weight="800" fill="{INK}">Monthly activity</text>
  <rect x="698" y="27" width="78" height="20" rx="10" fill="{MINT}" stroke="{INK}" stroke-width="1.1"/>
  <text x="737" y="40.5" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{INK}">12 months</text>
  <line x1="414" y1="{base_y}" x2="778" y2="{base_y}" stroke="{INK}" stroke-width="1.2" opacity="0.25"/>
  {"".join(bars)}
</svg>
"""


def build_bars_svg(title: str, pill_txt: str, pill_bg: str, items: list[tuple[str, str, float, str]]) -> str:
    rows = []
    ry = 62
    bar_x, bar_w, bar_h = 20, 354, 11
    for label, right_txt, ratio, color in items[:5]:
        fill_w = max(8.0, min(bar_w, bar_w * ratio))
        rows.append(
            f'<circle cx="{bar_x + 5}" cy="{ry + 4}" r="4" fill="{color}" stroke="{INK}" stroke-width="0.8"/>'
            f'<text x="{bar_x + 15}" y="{ry + 8}" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{INK}">{esc(label)}</text>'
            f'<text x="{bar_x + bar_w}" y="{ry + 8}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="600" fill="{MUTED}">{esc(right_txt)}</text>'
            f'<rect x="{bar_x}" y="{ry + 14}" width="{bar_w}" height="{bar_h}" rx="5.5" fill="#EFE8DD" stroke="{INK}" stroke-width="1"/>'
            f'<rect x="{bar_x}" y="{ry + 14}" width="{fill_w:.1f}" height="{bar_h}" rx="5.5" fill="{color}" stroke="{INK}" stroke-width="1"/>'
        )
        ry += 31 if len(items) <= 4 else 27

    h = 198
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 {h}" width="400" height="{h}" role="img" aria-label="{esc(title)}">
  <rect x="4" y="4" width="392" height="{h - 8}" rx="15" fill="{INK}"/>
  <rect x="1" y="1" width="392" height="{h - 8}" rx="15" fill="{CARD}" stroke="{INK}" stroke-width="2"/>
  <text x="20" y="34" font-family="{SANS}" font-size="15" font-weight="800" fill="{INK}">{esc(title)}</text>
  <rect x="296" y="18" width="78" height="22" rx="11" fill="{pill_bg}" stroke="{INK}" stroke-width="1.2"/>
  <text x="335" y="33" text-anchor="middle" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{INK}">{esc(pill_txt)}</text>
  <line x1="20" y1="48" x2="374" y2="48" stroke="#E5DCD0" stroke-width="1"/>
  {"".join(rows)}
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate warm editorial GitHub Analytics SVGs.")
    parser.add_argument("--username", default="Hithesh279")
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--from-json", default="", help="Seeded JSON input for offline generation.")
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

    (out_dir / "analytics-overview.svg").write_text(build_overview_svg(data), encoding="utf-8", newline="\n")

    raw_langs = {k: int(v) for k, v in data.get("languages", {}).items() if int(v) > 0}
    total_bytes = sum(raw_langs.values()) or 1
    byte_items = []
    for lang, sz in sorted(raw_langs.items(), key=lambda kv: -kv[1])[:4]:
        short = "Notebooks" if lang == "Jupyter Notebook" else lang
        pct = (sz / total_bytes) * 100
        byte_items.append((short, f"{pct:.1f}%", sz / total_bytes, LANG_COLORS.get(lang, CORAL)))
    (out_dir / "analytics-languages.svg").write_text(
        build_bars_svg("Code by language", "by bytes", SKY, byte_items), encoding="utf-8", newline="\n"
    )

    raw_repos = {k: int(v) for k, v in data.get("repo_languages", {}).items() if int(v) > 0}
    total_repos = sum(raw_repos.values()) or 1
    repo_items = []
    for lang, cnt in sorted(raw_repos.items(), key=lambda kv: -kv[1])[:4]:
        short = "Notebooks" if lang == "Jupyter Notebook" else lang
        word = "repo" if cnt == 1 else "repos"
        repo_items.append((short, f"{cnt} {word}", cnt / total_repos, LANG_COLORS.get(lang, AMBER)))
    (out_dir / "analytics-repos.svg").write_text(
        build_bars_svg("Repos by language", f"{total_repos} code", YELLOW, repo_items), encoding="utf-8", newline="\n"
    )

    print("Wrote analytics-overview.svg, analytics-languages.svg, analytics-repos.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
