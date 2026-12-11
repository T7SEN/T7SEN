"""Redraw assets/activity.svg from live GitHub data.

Run by .github/workflows/activity.yml once a day. Needs GITHUB_TOKEN in the
environment. Uses only the Python standard library. If the API call fails, the
script exits with an error and leaves the old SVG in place.
"""
import datetime as dt
import html
import json
import os
import sys
import urllib.request
from pathlib import Path

USER = "T7SEN"
SKIP_REPOS = {"T7SEN"}  # this repo: the Action's own commits must not show up
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity.svg"

VOID, SURF, RAISED, EDGE, MUTED, TEXT = "#07070A", "#111116", "#1C1C24", "#66667C", "#9A9AAB", "#EDEDF2"
VIOLET, GLOW = "#A855F7", "#A78BFA"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Mono',ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
BASE_CSS = (
    f"text{{font-family:{SANS}}} .m{{font-family:{MONO}}}"
    ".in{animation:fadeUp .9s cubic-bezier(.2,.8,.2,1) both}"
    "@keyframes fadeUp{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
)
esc = lambda s: html.escape(s, quote=True)

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { firstDay contributionDays { contributionCount } }
      }
    }
    repositories(first: 10, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name
        defaultBranchRef { target { ... on Commit {
          history(first: 1) { nodes { messageHeadline committedDate } }
        } } }
      }
    }
  }
}
"""


def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-activity-card"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        sys.exit(f"GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def clip(t, n):
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def build(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [(w["firstDay"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in cal["weeks"]]
    total = cal["totalContributions"]

    commits = []
    for repo in user["repositories"]["nodes"]:
        if repo["name"] in SKIP_REPOS or not repo["defaultBranchRef"]:
            continue
        hist = repo["defaultBranchRef"]["target"]["history"]["nodes"]
        if hist:
            commits.append((hist[0]["committedDate"], repo["name"], hist[0]["messageHeadline"]))
    commits = sorted(commits, reverse=True)[:3]

    W, H = 860, 250
    x0, base, bw, top = 32, 196, 7, 96
    mx = max([v for _, v in weeks] + [1])
    css = (
        "@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}"
        ".bar{transform-box:fill-box;transform-origin:bottom;animation:grow 1.2s cubic-bezier(.2,.8,.2,1) both}"
        f"@keyframes scan{{0%{{transform:translateX(0);opacity:0}}8%,92%{{opacity:1}}100%{{transform:translateX({len(weeks) * 9}px);opacity:0}}}}"
        ".scan{animation:scan 6s linear infinite}"
    )
    b = [
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{SURF}" stroke="{RAISED}"/>',
        f'<defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>',
        f'<rect x="40" y=".5" width="{W-80}" height="1" fill="url(#hl)"/>',
        f'<text x="32" y="42" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">ACTIVITY · LAST 12 MONTHS</text>',
        f'<text x="{W-32}" y="42" text-anchor="end" class="m" font-size="11" letter-spacing="1.5" fill="{MUTED}">UPDATED DAILY BY A GITHUB ACTION</text>',
        f'<text x="32" y="78" font-size="26" font-weight="700" fill="{TEXT}">{total} '
        f'<tspan font-size="13" font-weight="400" fill="{MUTED}">contributions in the last year</tspan></text>',
    ]
    last_month = None
    for i, (day, v) in enumerate(weeks):
        x = x0 + i * 9
        b.append(f'<rect x="{x}" y="{base-3}" width="{bw}" height="3" rx="1.5" fill="{RAISED}"/>')
        if v:
            h = max(6, (base - top) * v / mx)
            b.append(f'<rect x="{x}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="2" fill="{VIOLET}" '
                     f'fill-opacity="{.45 + .55 * v / mx:.2f}" class="bar" style="animation-delay:{i*.02:.2f}s"/>')
        month = dt.date.fromisoformat(day).month
        if month != last_month and month in (1, 4, 7, 10) and i < len(weeks) - 3:
            b.append(f'<text x="{x}" y="{base+18}" class="m" font-size="10" fill="{MUTED}">'
                     f'{dt.date(2000, month, 1).strftime("%b").upper()}</text>')
        last_month = month
    b.append(f'<rect x="{x0}" y="{top-6}" width="2" height="{base-top+6}" fill="{GLOW}" fill-opacity=".5" class="scan"/>')

    lx = 540
    b.append(f'<line x1="{lx-20}" y1="64" x2="{lx-20}" y2="{H-28}" stroke="{RAISED}"/>')
    b.append(f'<text x="{lx}" y="76" class="m" font-size="10.5" letter-spacing="2" fill="{MUTED}">LATEST COMMITS</text>')
    for i, (when, repo, msg) in enumerate(commits):
        y = 106 + i * 42
        d = dt.datetime.fromisoformat(when.replace("Z", "+00:00"))
        b.append(f'<g class="in" style="animation-delay:{.4+i*.2:.1f}s">'
                 f'<text x="{lx}" y="{y}" class="m" font-size="12" font-weight="700" fill="{TEXT}">{esc(repo)}'
                 f'<tspan fill="{MUTED}" font-weight="400">  ·  {d:%b} {d.day}</tspan></text>'
                 f'<text x="{lx}" y="{y+17}" font-size="12" fill="{MUTED}">{esc(clip(msg, 44))}</text></g>')

    label = f"Activity over the last 12 months: {total} contributions, and the latest public commits."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="{esc(label)}"><title>{esc(label)}</title><style>{BASE_CSS}{css}</style>{"".join(b)}</svg>')


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(fetch()), encoding="utf-8")
    print("wrote", out)
