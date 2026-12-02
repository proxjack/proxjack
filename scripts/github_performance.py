"""Generate assets/github-performance.svg: a datasheet/oscilloscope-style view of
GitHub activity for one user. No dependencies; needs a token in GITHUB_TOKEN.

Usage: python scripts/github_performance.py <login> <output.svg>
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from xml.sax.saxutils import escape

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

# Palette (validated for the #0d3b2c board surface, see header.svg)
BOARD, SCREEN, GRID = "#0d3b2c", "#08261c", "#1f5c45"
TRACE = "#b98226"           # copper, the single data series
INK, INK2 = "#e9efe9", "#a9c2b6"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def streaks(days):
    """days: list of (date, count) oldest->newest. Returns (current, longest)."""
    longest = run = 0
    for _, c in days:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    current = 0
    tail = list(days)
    if tail and tail[-1][1] == 0:      # today not over yet: don't break the streak
        tail = tail[:-1]
    for _, c in reversed(tail):
        if c == 0:
            break
        current += 1
    return current, longest


def render(user: dict, login: str) -> str:
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    week_start = [w["contributionDays"][0]["date"] for w in cal["weeks"]]
    cur, longest = streaks(days)
    active = sum(1 for _, c in days if c > 0)
    stars = sum(n["stargazerCount"] for n in user["repositories"]["nodes"])

    lang = {}
    for n in user["repositories"]["nodes"]:
        for e in n["languages"]["edges"]:
            lang[e["node"]["name"]] = lang.get(e["node"]["name"], 0) + e["size"]
    tot = sum(lang.values()) or 1
    top = sorted(lang.items(), key=lambda kv: -kv[1])[:5]

    W, H = 900, 380
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
      f'aria-label="GitHub activity of {escape(login)}: {cal["totalContributions"]} contributions in the last year, '
      f'peak {max(weeks) if weeks else 0} in one week, current streak {cur} days, longest streak {longest} days.">')
    a(f'<style>text{{font-family:{MONO}}}</style>')
    a(f'<rect width="{W}" height="{H}" rx="14" fill="{BOARD}"/>')
    a(f'<text x="20" y="34" fill="{INK}" font-size="14" font-weight="700">FIG. 1  Contributions vs. Time</text>')
    a(f'<text x="20" y="54" fill="{INK2}" font-size="11">CH1 · contributions per week · last 52 weeks · github.com/{escape(login)}</text>')

    # --- scope screen -------------------------------------------------------
    sx, sy, sw, sh = 20, 70, 580, 260
    a(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="6" fill="{SCREEN}" stroke="#000" stroke-width="2"/>')
    px, py, pw, ph = sx + 44, sy + 16, sw - 60, sh - 52
    for i in range(11):
        x = px + pw * i / 10
        dash = '' if i in (0, 5, 10) else ' stroke-dasharray="2 3"'
        a(f'<line x1="{x:.1f}" y1="{py}" x2="{x:.1f}" y2="{py+ph}" stroke="{GRID}" stroke-width="1"{dash}/>')
    top_y = max(4, -(-max(weeks or [0]) // 4) * 4)   # round the scale up to a multiple of 4
    for i in range(5):
        y = py + ph * i / 4
        dash = '' if i in (0, 4) else ' stroke-dasharray="2 3"'
        a(f'<line x1="{px}" y1="{y:.1f}" x2="{px+pw}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"{dash}/>')
        a(f'<text x="{px-8}" y="{y+4:.1f}" fill="{INK2}" font-size="10" text-anchor="end">{int(top_y*(4-i)/4)}</text>')
    n = len(weeks)
    X = lambda i: px + (pw * i / (n - 1) if n > 1 else 0)
    Y = lambda v: py + ph - v / top_y * ph
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(weeks))
    if n:
        a(f'<polygon points="{X(0):.1f},{py+ph} {pts} {X(n-1):.1f},{py+ph}" fill="{TRACE}" fill-opacity=".14"/>')
        a(f'<polyline points="{pts}" fill="none" stroke="{TRACE}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
        pk = max(range(n), key=lambda i: weeks[i])
        if weeks[pk] > 0:
            anchor = "end" if pk > n * 0.75 else "start"
            dx = -10 if anchor == "end" else 10
            a(f'<circle cx="{X(pk):.1f}" cy="{Y(weeks[pk]):.1f}" r="5" fill="{TRACE}" stroke="{SCREEN}" stroke-width="2"/>')
            a(f'<text x="{X(pk)+dx:.1f}" y="{Y(weeks[pk])+4:.1f}" fill="{INK}" font-size="10" text-anchor="{anchor}">'
              f'peak {weeks[pk]}</text>')
    # month ticks
    seen = set()
    for i, d in enumerate(week_start):
        m = d[:7]
        if m not in seen and i > 0 and d[8:10] <= "07":
            seen.add(m)
            a(f'<text x="{X(i):.1f}" y="{py+ph+16}" fill="{INK2}" font-size="10" text-anchor="middle">'
              f'{dt.date.fromisoformat(d).strftime("%b")}</text>')
    a(f'<text x="{sx+10}" y="{sy+sh-10}" fill="{INK2}" font-size="10">CH1 {top_y//4}/div</text>')
    a(f'<text x="{sx+sw-10}" y="{sy+sh-10}" fill="{INK2}" font-size="10" text-anchor="end">1 div ≈ 5 weeks</text>')

    # --- measurements panel -----------------------------------------------
    mx, my, mw = 620, 70, 260
    a(f'<rect x="{mx}" y="{my}" width="{mw}" height="146" rx="6" fill="{SCREEN}" stroke="#000" stroke-width="2"/>')
    a(f'<text x="{mx+12}" y="{my+20}" fill="{INK}" font-size="11" font-weight="700">MEASUREMENTS</text>')
    rows = [
        ("Contributions (1y)", cal["totalContributions"]),
        ("Commits", cc["totalCommitContributions"]),
        ("Pull requests", cc["totalPullRequestContributions"]),
        ("Active days", active),
        ("Current streak", f"{cur} d"),
        ("Longest streak", f"{longest} d"),
    ]
    for i, (k, v) in enumerate(rows):
        y = my + 42 + i * 17
        a(f'<text x="{mx+12}" y="{y}" fill="{INK2}" font-size="11">{k}</text>')
        a(f'<text x="{mx+mw-12}" y="{y}" fill="{INK}" font-size="11" text-anchor="end">{v}</text>')

    ly = my + 160
    a(f'<rect x="{mx}" y="{ly}" width="{mw}" height="100" rx="6" fill="{SCREEN}" stroke="#000" stroke-width="2"/>')
    a(f'<text x="{mx+12}" y="{ly+20}" fill="{INK}" font-size="11" font-weight="700">TOP LANGUAGES</text>')
    for i, (name, size) in enumerate(top[:4]):
        y = ly + 36 + i * 16
        pct = size / tot * 100
        bw = max(2, (mw - 150) * pct / 100)
        a(f'<text x="{mx+12}" y="{y+4}" fill="{INK2}" font-size="10">{escape(name)}</text>')
        a(f'<rect x="{mx+90}" y="{y-4}" width="{bw:.1f}" height="8" rx="2" fill="{TRACE}"/>')
        a(f'<text x="{mx+mw-12}" y="{y+4}" fill="{INK}" font-size="10" text-anchor="end">{pct:.0f}%</text>')

    a(f'<text x="20" y="{H-16}" fill="{INK2}" font-size="10">Public repos {user["repositories"]["totalCount"]} · '
      f'Stars {stars} · Followers {user["followers"]["totalCount"]}</text>')
    a(f'<text x="{W-20}" y="{H-16}" fill="{INK2}" font-size="10" text-anchor="end">'
      f'Updated {dt.date.today().isoformat()} · auto-generated</text>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    login, out = sys.argv[1], sys.argv[2]
    token = os.environ.get("GITHUB_TOKEN") or sys.exit("GITHUB_TOKEN is not set")
    svg = render(fetch(login, token), login)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(f"wrote {out}")
