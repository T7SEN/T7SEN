"""Orbit v2: the refined skin.

- Every SVG's still frame is the finished frame; motion is CSS keyframes that
  switch off under prefers-reduced-motion (same approach as fm-t7ui's banners).
- System font stack led by Segoe UI, as in fm-t7ui's banners; no web fonts.
- Planets move with CSS offset-path and get depth (bigger and brighter in
  front, smaller and dimmer behind the core).
- Every card motif sits in the same frame and shows a complete picture.

Usage: python -I scripts/build.py

Writes README.md and the cards in assets/ that the README uses. It never
touches assets/activity.svg: the Activity workflow (scripts/activity.py)
owns that card and redraws it with live numbers. The other drawings in this
file are design options that are not on the page, so they are not written.
"""
import sys, math, random, html, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
LIVE_CARD = "activity.svg"  # drawn by scripts/activity.py, never here

VOID, SURF, RAISED, EDGE, MUTED, TEXT = "#07070A", "#111116", "#1C1C24", "#66667C", "#9A9AAB", "#EDEDF2"
VIOLET, GLOW, GREEN, AMBER, RED, BLUE = "#A855F7", "#A78BFA", "#4ADE80", "#FBBF24", "#F87171", "#60A5FA"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Mono',ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
LANG = {"TypeScript": "#3178C6", "C#": "#178600", "Rust": "#DEA584", "JavaScript": "#F1E05A",
        "Python": "#4B8BBE", "PowerShell": "#5391FE", "HTML": "#E34C26", "CSS": "#9F7AEA"}
esc = lambda s: html.escape(s, quote=True)
def tw(t, size):  # rough advance width for Segoe UI-like sans
    w = 0
    for ch in t:
        if ch in "ilj.,:;'|!": w += .26
        elif ch in "frt ()/-": w += .34
        elif ch in "mwMW": w += .82
        elif ch.isupper() or ch in "#%&": w += .64
        elif ch.isdigit(): w += .55
        else: w += .52
    return w * size

BASE_CSS = f"""
text{{font-family:{SANS}}} .m{{font-family:{MONO}}}
.a{{animation-timing-function:cubic-bezier(.45,0,.55,1);animation-iteration-count:infinite}}
.in{{animation:fadeUp .9s cubic-bezier(.2,.8,.2,1) both}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""

def svg(w, h, body, label, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title><style>{BASE_CSS}{css}</style>{body}</svg>')

# ======================================================================= HERO
PLANETS = [  # name, ring, phase (0..1 along the orbit), colour
    ("T7UI", 0, .10, LANG["C#"]), ("ResSwap", 0, .60, LANG["Rust"]),
    ("Coup Online", 1, .02, LANG["TypeScript"]), ("ArcheLab", 1, .36, LANG["TypeScript"]), ("t7sen-url", 1, .69, LANG["TypeScript"]),
    ("Leviathan", 2, .20, LANG["TypeScript"]), ("SystemSeven", 2, .53, LANG["TypeScript"]), ("t7sen.com", 2, .86, VIOLET),
]
RINGS = [(84, 30, 22), (140, 52, 34), (196, 76, 50)]  # rx, ry, seconds per orbit
CX, CY, TILT = 600, 196, -12

def ring_path(rx, ry):
    t = math.radians(TILT); pts = []
    for k in range(0, 97):
        a = 2 * math.pi * k / 96  # k=0 is the right-hand side; clockwise on screen (y down)
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((CX + x * math.cos(t) - y * math.sin(t), CY + x * math.sin(t) + y * math.cos(t)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

def hero():
    W, H = 860, 400
    rnd = random.Random(7)
    css = ["@keyframes tw{0%,100%{opacity:.15}50%{opacity:.9}}",
           "@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.12)}}",
           "@keyframes dash{to{stroke-dashoffset:-64}}",
           "@keyframes blink{0%,100%{opacity:1}50%{opacity:.3}}",
           "@keyframes shoot{0%,86%{opacity:0;transform:translate(380px,30px)}89%{opacity:.9}100%{opacity:0;transform:translate(660px,120px)}}",
           # depth: 0% right, 25% front (bottom), 50% left, 75% back (top)
           "@keyframes orbit{0%{offset-distance:0%;transform:scale(1);opacity:.9}25%{transform:scale(1.18);opacity:1}50%{transform:scale(1);opacity:.9}"
           "75%{transform:scale(.72);opacity:.45}100%{offset-distance:100%;transform:scale(1);opacity:.9}}",
           ".p{offset-rotate:0deg;animation:orbit linear infinite}",
           ".core{transform-box:fill-box;transform-origin:center;animation:pulse 5s ease-in-out infinite}"]
    b = [f'<defs><radialGradient id="core" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff"/><stop offset=".22" stop-color="{GLOW}"/><stop offset=".6" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="neb" cx="68%" cy="48%" r="55%"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".22"/><stop offset="1" stop-color="{VOID}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{VOID}"/><stop offset=".6" stop-color="{VOID}" stop-opacity=".9"/><stop offset="1" stop-color="{VOID}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="ringG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{EDGE}" stop-opacity=".25"/><stop offset="1" stop-color="{GLOW}" stop-opacity=".7"/></linearGradient>'
         f'<clipPath id="card"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs><g clip-path="url(#card)">',
         f'<rect width="{W}" height="{H}" fill="{VOID}"/><rect width="{W}" height="{H}" fill="url(#neb)"/>']
    for i in range(120):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([.5, .6, .7, .8, 1.0, 1.2])
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{TEXT if rnd.random() < .75 else GLOW}" opacity=".35" '
                 f'style="animation:tw {rnd.uniform(2.5,6):.1f}s ease-in-out {-rnd.uniform(0,6):.1f}s infinite"/>')
    b.append(f'<line x1="0" y1="0" x2="54" y2="16" stroke="{TEXT}" stroke-width="1.2" stroke-linecap="round" opacity="0" style="animation:shoot 11s linear infinite"/>')
    paths = [ring_path(rx, ry) for rx, ry, _ in RINGS]
    # back half of each ring (top) dimmer, front half brighter: one gradient stroke does it
    for k, p in enumerate(paths):
        b.append(f'<path d="{p}" fill="none" stroke="url(#ringG)" stroke-dasharray="2 6" style="animation:dash {6+k*2}s linear infinite"/>')
    # planets behind the core first (drawn before it), then the core, then the rest:
    # depth changes over time, so all planets go in one layer above a soft core
    b.append(f'<circle cx="{CX}" cy="{CY}" r="48" fill="url(#core)" class="core"/><circle cx="{CX}" cy="{CY}" r="8" fill="#fff"/>')
    for name, ring, phase, col in PLANETS:
        rx, ry, dur = RINGS[ring]
        b.append(f'<g class="p" style="offset-path:path(\'{paths[ring]}\');offset-distance:{phase*100:.0f}%;animation-duration:{dur}s;animation-delay:-{phase*dur:.2f}s">'
                 f'<circle r="12" fill="{col}" opacity=".16"/><circle r="5.5" fill="{col}"/><circle r="5.5" fill="none" stroke="#fff" stroke-opacity=".55"/>'
                 f'<text x="10" y="-8" font-size="9.5" font-weight="500" fill="{TEXT}" fill-opacity=".82" stroke="{VOID}" stroke-width="2.5" paint-order="stroke">{esc(name)}</text></g>')
    b.append(f'<rect width="455" height="{H}" fill="url(#fadeL)"/>')
    b.append(f'<text x="44" y="94" class="m in" font-size="12" letter-spacing="3" fill="{GLOW}">SOFTWARE DEVELOPER · SAUDI ARABIA</text>')
    b.append(f'<text x="41" y="162" class="in" font-size="66" font-weight="800" letter-spacing="3" fill="{TEXT}" style="animation-delay:.1s">T7SEN</text>')
    for i, ln in enumerate(["I build things and ship them: web apps,", "an online card game, a Windows tray app,", "a Football Manager mod and Discord bots."]):
        b.append(f'<text x="44" y="{206+i*25}" class="in" font-size="16.5" fill="{MUTED}" style="animation-delay:{.3+i*.12:.2f}s">{esc(ln)}</text>')
    x = 44
    for i, (c, col) in enumerate([("TypeScript", LANG["TypeScript"]), ("C#", LANG["C#"]), ("Rust", LANG["Rust"])]):
        w = round(tw(c, 12.5) + 40)
        b.append(f'<g class="in" style="animation-delay:{.7+i*.1:.1f}s"><rect x="{x}" y="296" width="{w}" height="26" rx="13" fill="{RAISED}" stroke="{EDGE}" stroke-opacity=".6"/>'
                 f'<circle cx="{x+14}" cy="309" r="4" fill="{col}"/><text x="{x+24+(w-34)/2:.1f}" y="313.5" text-anchor="middle" font-size="12.5" fill="{TEXT}">{c}</text></g>')
        x += w + 8
    b.append(f'<g class="in" style="animation-delay:1s"><circle cx="50" cy="352" r="4" fill="{GREEN}" style="animation:blink 2.4s ease-in-out infinite"/>'
             f'<text x="62" y="356.5" font-size="13" fill="{TEXT}">Open to full-time roles and freelance work</text></g>')
    b.append(f'</g><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{RAISED}"/>')
    return svg(W, H, "".join(b), "T7SEN, software developer in Saudi Arabia. Projects in orbit: " + ", ".join(p[0] for p in PLANETS) + ".", "".join(css))

# ====================================================================== CARDS
CARDS = [
    dict(slug="t7ui", name="T7UI", kind="Game mod", kicker="C# · BepInEx 6 · GPL-3.0", status="Beta", lang="C#",
         text="Football Manager 27 shows condition and sharpness as icons. T7UI shows them as colored percentages.",
         href="https://github.com/T7SEN/fm-t7ui"),
    dict(slug="coup", name="Coup Online", kind="Multiplayer game", kicker="TypeScript · Durable Objects", status="In development", lang="TypeScript",
         text="The bluffing card game, online in real time. Rooms run on the server and dropped players can rejoin.",
         href="https://github.com/T7SEN/coup-online"),
    dict(slug="archelab", name="ArcheLab", kind="Web app", kicker="Next.js · Vercel", status="Live", lang="TypeScript",
         text="Free fan tools for The First Descendant. The first one builds chat messages in the game's colors.",
         href="https://github.com/T7SEN/ArcheLab"),
    dict(slug="resswap", name="ResSwap", kind="Desktop app", kicker="Rust · Tauri 2 · React · MIT", status="Open source", lang="Rust",
         text="A Windows tray app that puts a monitor on a stretched resolution for games, then back again.",
         href="https://github.com/T7SEN/ResSwap"),
    dict(slug="leviathan", name="Leviathan", kind="Discord bot", kicker="TypeScript · discord.js · SQLite", status="Public repo", lang="TypeScript",
         text="A Discord leveling bot. Members earn XP in chat and voice, with ranks, seasons and anti-spam.",
         href="https://github.com/T7SEN/Leviathan-old"),
    dict(slug="systemseven", name="SystemSeven", kind="Discord bot", kicker="TypeScript · Twitch API", status="Private", lang="TypeScript",
         text="A Discord bot that posts when a Twitch stream goes live. Slash commands manage the alerts.",
         href=None),
    dict(slug="t7sen-url", name="t7sen-url", kind="Web app", kicker="Next.js 16 · React 19", status="Live", lang="TypeScript",
         text="My link page. It has a live Twitch card and /go/ short links that count their clicks.",
         href="https://github.com/T7SEN/t7sen-url"),
    dict(slug="portfolio", name="t7sen.com v2", kind="3D website", kicker="three.js WebGPU · TSL", status="In progress", lang="TypeScript",
         text="My next site. A particle field on the GPU that re-forms into each project. Out in 2027.",
         href="https://github.com/T7SEN/portfolio"),
]
STATUS = {"Live": GREEN, "Beta": GLOW, "In development": AMBER, "Open source": BLUE, "Public repo": MUTED, "Private": MUTED, "In progress": AMBER}

MOTIF_CSS = {
    "t7ui": "@keyframes icon{0%,40%{opacity:1}50%,90%{opacity:0}100%{opacity:1}}@keyframes pct{0%,40%{opacity:0}50%,90%{opacity:1}100%{opacity:0}}"
            ".ic{animation:icon 6s infinite;opacity:0}.pc{animation:pct 6s infinite}",
    "coup": "@keyframes flip{0%,70%{transform:scaleX(1)}78%{transform:scaleX(0)}86%,100%{transform:scaleX(1)}}"
            ".cd{transform-box:fill-box;transform-origin:center;animation:flip 4.5s infinite}",
    "archelab": "@keyframes hue{0%,100%{fill:#F87171}25%{fill:#FBBF24}50%{fill:#4ADE80}75%{fill:#60A5FA}}@keyframes caret{0%,100%{opacity:1}50%{opacity:0}}"
                "".join("@keyframes t%d{0%%{opacity:0}%.2f%%{opacity:1}88%%{opacity:0}100%%{opacity:0}}" % (i, (.5 + i * .22) / 6 * 100) for i in range(8))
                + "@keyframes mv{0%{transform:translateX(0)}" + "".join("%.2f%%{transform:translateX(%dpx)}" % ((.5 + i * .22) / 6 * 100, (i + 1) * 9) for i in range(8))
                + "88%{transform:translateX(0)}100%{transform:translateX(0)}}",
    "resswap": "@keyframes st{0%,30%{transform:scaleX(.62)}45%,85%{transform:scaleX(1)}100%{transform:scaleX(.62)}}"
               ".sw{transform-box:fill-box;transform-origin:center;animation:st 6s infinite}",
    "leviathan": "@keyframes xp{0%{transform:scaleX(.15)}70%{transform:scaleX(1)}72%,100%{transform:scaleX(.15)}}@keyframes up{0%,68%{opacity:0;transform:translateY(4px)}74%,95%{opacity:1;transform:none}100%{opacity:0}}"
                 ".xp{transform-box:fill-box;transform-origin:left;animation:xp 5s infinite}.lu{animation:up 5s infinite}",
    "systemseven": "@keyframes pop{0%{opacity:0;transform:translateY(8px)}12%,85%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-4px)}}@keyframes live{0%,100%{opacity:1}50%{opacity:.45}}"
                   ".al{animation:pop 5s infinite}.lv{animation:live 1.2s infinite}",
    "t7sen-url": "@keyframes rip{0%{transform:scale(.3);opacity:.9}100%{transform:scale(2.2);opacity:0}}@keyframes cnt1{0%,49%{opacity:1}50%,100%{opacity:0}}@keyframes cnt2{0%,49%{opacity:0}50%,100%{opacity:1}}"
                 ".rp{transform-box:fill-box;transform-origin:center;animation:rip 2s ease-out infinite}.c1{animation:cnt1 4s steps(1) infinite;opacity:0}.c2{animation:cnt2 4s steps(1) infinite}",
    "portfolio": "@keyframes spin{to{transform:rotate(360deg)}}.sp{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}",
}

def motif(slug, x, y, rnd):
    """Content for a 128x100 frame whose top-left is (x, y). The still frame is complete."""
    o = []
    cx = x + 64
    if slug == "t7ui":  # condition icons become coloured percentages
        rows = [("Condition", "96%", GREEN), ("Sharpness", "81%", AMBER), ("Condition", "58%", RED)]
        for i, (lab, pct, col) in enumerate(rows):
            yy = y + 26 + i * 25
            o.append(f'<text x="{x+12}" y="{yy}" font-size="10" fill="{MUTED}">{lab}</text>')
            o.append(f'<g class="ic"><circle cx="{x+104}" cy="{yy-3.5}" r="6.5" fill="none" stroke="{col}" stroke-width="2"/><path d="M{x+100} {yy-3.5}h8" stroke="{col}" stroke-width="2"/></g>')
            o.append(f'<text x="{x+116}" y="{yy}" text-anchor="end" class="m pc" font-size="12" font-weight="700" fill="{col}">{pct}</text>')
    elif slug == "coup":
        for i, s in enumerate(["♛", "♜", "♞"]):
            px = x + 26 + i * 38
            o.append(f'<g class="cd" style="animation-delay:{i*.5}s"><rect x="{px-14}" y="{y+26}" width="28" height="44" rx="4" fill="{RAISED}" stroke="{GLOW}" stroke-opacity=".75"/>'
                     f'<text x="{px}" y="{y+54}" text-anchor="middle" font-size="16" fill="{GLOW}">{s}</text></g>')
        o.append(f'<text x="{cx}" y="{y+88}" text-anchor="middle" class="m" font-size="9.5" fill="{MUTED}">LIVE ROOM</text>')
    elif slug == "archelab":
        o.append(f'<rect x="{x+12}" y="{y+24}" width="104" height="40" rx="9" fill="{RAISED}"/>')
        cw, x0 = 9, x + 24
        chars = [("G", 0), ("G", 0), (" ", 0), ("W", -2), ("P", -2), (" ", 0), ("!", -4), ("!", -4)]
        for i, (ch, d) in enumerate(chars):
            if ch != " ":
                o.append(f'<text x="{x0+i*cw}" y="{y+50}" class="m" font-size="15" font-weight="800" fill="{RED}" '
                         f'style="animation:t{i} 6s step-end infinite,hue 8s linear {d}s infinite">{ch}</text>')
        o.append(f'<rect x="{x0}" y="{y+36}" width="2" height="18" fill="{TEXT}" style="transform:translateX({len(chars)*cw}px);animation:mv 6s step-end infinite,caret 1s steps(1) infinite"/>')
        o.append(f'<text x="{cx}" y="{y+84}" text-anchor="middle" class="m" font-size="9.5" fill="{MUTED}">IN-GAME COLORS</text>')
    elif slug == "resswap":
        o.append(f'<rect x="{x+16}" y="{y+16}" width="96" height="58" rx="5" fill="none" stroke="{EDGE}"/>'
                 f'<rect x="{x+56}" y="{y+74}" width="16" height="7" fill="{EDGE}"/><rect x="{x+46}" y="{y+81}" width="36" height="3" rx="1.5" fill="{EDGE}"/>')
        o.append(f'<rect x="{x+20}" y="{y+20}" width="88" height="50" rx="2" fill="{VIOLET}" opacity=".6" class="sw"/>')
        o.append(f'<text x="{cx}" y="{y+49}" text-anchor="middle" class="m" font-size="10" fill="{TEXT}">1440×1080</text>')
    elif slug == "leviathan":
        o.append(f'<text x="{x+14}" y="{y+36}" class="m" font-size="11" fill="{MUTED}">LEVEL</text><text x="{x+58}" y="{y+37}" class="m" font-size="17" font-weight="700" fill="{TEXT}">13</text>')
        o.append(f'<text x="{x+84}" y="{y+36}" class="m lu" font-size="10" fill="{GREEN}" opacity="0">▲ UP</text>')
        o.append(f'<rect x="{x+14}" y="{y+48}" width="100" height="9" rx="4.5" fill="{RAISED}"/><rect x="{x+14}" y="{y+48}" width="100" height="9" rx="4.5" fill="{VIOLET}" class="xp" style="transform:scaleX(.7)"/>')
        o.append(f'<text x="{x+14}" y="{y+80}" class="m" font-size="9.5" fill="{MUTED}">CHAT + VOICE XP</text>')
    elif slug == "systemseven":
        o.append(f'<g class="al"><rect x="{x+12}" y="{y+22}" width="104" height="54" rx="8" fill="{RAISED}"/><rect x="{x+12}" y="{y+22}" width="4" height="54" rx="2" fill="{VIOLET}"/>'
                 f'<rect x="{x+24}" y="{y+32}" width="36" height="15" rx="3" fill="#EF4444" class="lv"/><text x="{x+42}" y="{y+43}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#fff">LIVE</text>'
                 f'<rect x="{x+24}" y="{y+55}" width="78" height="5" rx="2.5" fill="{EDGE}"/><rect x="{x+24}" y="{y+64}" width="52" height="5" rx="2.5" fill="{EDGE}" opacity=".6"/></g>')
    elif slug == "t7sen-url":
        o.append(f'<rect x="{x+12}" y="{y+24}" width="104" height="28" rx="14" fill="{RAISED}"/><text x="{x+24}" y="{y+42}" class="m" font-size="11" fill="{TEXT}">/go/stream</text>')
        o.append(f'<circle cx="{x+100}" cy="{y+38}" r="6" fill="none" stroke="{GLOW}" class="rp"/>')
        o.append(f'<text x="{x+14}" y="{y+76}" class="m" font-size="10" fill="{MUTED}">CLICKS</text>'
                 f'<text x="{x+114}" y="{y+76}" text-anchor="end" class="m c1" font-size="11" font-weight="700" fill="{TEXT}">+1</text>'
                 f'<text x="{x+114}" y="{y+76}" text-anchor="end" class="m c2" font-size="11" font-weight="700" fill="{GLOW}">counted</text>')
    elif slug == "portfolio":
        dots = []
        for i in range(110):
            a = rnd.uniform(0, 2 * math.pi); d = rnd.random() ** .6 * 40
            px, py = cx + math.cos(a + d / 18) * d * 1.3, y + 50 + math.sin(a + d / 18) * d * .8
            dots.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{.5+(1-d/40)*1.3:.2f}" fill="{GLOW if i % 3 else VIOLET}" opacity="{.25+(1-d/40)*.7:.2f}"/>')
        o.append(f'<g class="sp">{"".join(dots)}</g>')
    return "".join(o)

def card(c, i):
    W, H = 420, 176
    rnd = random.Random(i + 3)
    col, sc = LANG[c["lang"]], STATUS[c["status"]]
    fx, fy = W - 150, 54
    css = ("@keyframes sweep{from{transform:translateX(-420px)}to{transform:translateX(420px)}}"
           f".sw8{{animation:sweep 7s linear {-i*.9:.1f}s infinite}}" + MOTIF_CSS[c["slug"]])
    b = [f'<defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{GLOW}" stop-opacity="0"/><stop offset=".5" stop-color="{GLOW}" stop-opacity=".9"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="edge"><path clip-rule="evenodd" d="M14 0H{W-14}A14 14 0 0 1 {W} 14V{H-14}A14 14 0 0 1 {W-14} {H}H14A14 14 0 0 1 0 {H-14}V14A14 14 0 0 1 14 0Z M14 1.3H{W-14}A12.7 12.7 0 0 1 {W-1.3} 14V{H-14}A12.7 12.7 0 0 1 {W-14} {H-1.3}H14A12.7 12.7 0 0 1 1.3 {H-14}V14A12.7 12.7 0 0 1 14 1.3Z"/></clipPath></defs>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{SURF}" stroke="{RAISED}"/>',
         f'<g clip-path="url(#edge)"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#hl)" class="sw8"/></g>']
    b.append(f'<text x="22" y="34" class="m" font-size="10.5" letter-spacing="1.2" fill="{MUTED}">{esc(c["kind"].upper())}</text>')
    sw = 20 + len(c["status"]) * 6.6
    b.append(f'<rect x="{W-20-sw:.1f}" y="20" width="{sw:.1f}" height="22" rx="11" fill="{sc}" fill-opacity=".12" stroke="{sc}" stroke-opacity=".45"/>'
             f'<circle cx="{W-20-sw+11:.1f}" cy="31" r="3" fill="{sc}"/><text x="{W-20-sw+19:.1f}" y="35" font-size="11" fill="{sc}">{esc(c["status"])}</text>')
    name = esc(c["name"]) + (f'<tspan dx="6" font-size="15" fill="{GLOW}">↗</tspan>' if c["href"] else "")
    b.append(f'<text x="22" y="64" font-size="21" font-weight="700" fill="{TEXT}">{name}</text>')
    for k, ln in enumerate(textwrap.wrap(c["text"], 36)[:3]):
        b.append(f'<text x="22" y="{90+k*18}" font-size="12.8" fill="{MUTED}">{esc(ln)}</text>')
    b.append(f'<circle cx="26" cy="{H-20}" r="4" fill="{col}"/><text x="36" y="{H-16}" font-size="11" fill="{MUTED}">{esc(c["kicker"])}</text>')
    b.append(f'<rect x="{fx}" y="{fy}" width="128" height="100" rx="10" fill="{VOID}" stroke="{RAISED}"/>')
    b.append(motif(c["slug"], fx, fy, rnd))
    return svg(W, H, "".join(b), f'{c["name"]} ({c["kind"]}, {c["status"]}): {c["text"]}', css)

# ====================================================================== STACK
def _r(*names): return [(n, LANG.get(n)) for n in names]
ROWS = [  # every name below is used in at least one of T7SEN's repos
    _r("TypeScript", "Next.js", "React", "C#", "Tailwind CSS", "shadcn/ui", "Rust", "three.js", "GSAP", "Motion",
       "JavaScript", "Lenis", "Radix UI", "Python", "Tauri 2", "Vite"),
    _r("Cloudflare Workers", "Durable Objects", "Hono", "PowerShell", "Drizzle ORM", "Better Auth", "SQLite", "Upstash Redis",
       "Vercel", "Fastify", "HTML", "Firebase", "Zod", "Liveblocks", "Vercel AI SDK"),
    _r("discord.js", "BepInEx 6", "HarmonyX", "Il2CppInterop", "CSS", "Capacitor", "ProseMirror", "Twitch API", "Sentry",
       "PostHog", "Resend", "Vitest", "Playwright", "xUnit", "ESLint", "Prettier"),
]
def pill(x, y, t, col, k=0):
    w = round(tw(t, 13) + (42 if col else 30))
    tx = x + (25 + (w - 35) / 2 if col else w / 2)
    if col:  # languages: tinted pill, colored dot with a slow glow
        return w, (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".55"/>'
                   f'<circle cx="{x+15}" cy="{y+15}" r="7" fill="{col}" fill-opacity=".25" class="gl" style="animation-delay:{-k*.9:.1f}s"/>'
                   f'<circle cx="{x+15}" cy="{y+15}" r="3.6" fill="{col}"/>'
                   f'<text x="{tx:.1f}" y="{y+19.7}" text-anchor="middle" font-size="13" font-weight="600" fill="{TEXT}">{esc(t)}</text>')
    return w, (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{RAISED}" fill-opacity=".7" stroke="{EDGE}" stroke-opacity=".4"/>'
               f'<text x="{tx:.1f}" y="{y+19.7}" text-anchor="middle" font-size="13" fill="{TEXT}" fill-opacity=".78">{esc(t)}</text>')
def stack():
    W, H, gap = 860, 204, 10
    css = ["@keyframes gl{0%,100%{transform:scale(.7);opacity:0}50%{transform:scale(1.15);opacity:1}}"
           ".gl{transform-box:fill-box;transform-origin:center;animation:gl 3.6s ease-in-out infinite}"]
    nl = sum(1 for row in ROWS for _, c in row if c); nt = sum(len(r) for r in ROWS) - nl
    b = [f'<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".07" stop-color="#000"/><stop offset=".17" stop-color="#fff"/>'
         f'<stop offset=".83" stop-color="#fff"/><stop offset=".93" stop-color="#000"/><stop offset="1" stop-color="#000"/></linearGradient>'
         f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>'
         f'<linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{SURF}" stroke="{RAISED}"/>',
         f'<rect x="40" y=".5" width="{W-80}" height="1" fill="url(#hl)"/>',
         f'<text x="32" y="42" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">TOOLS I SHIP WITH</text>',
         f'<text x="{W-32}" y="42" text-anchor="end" class="m" font-size="11" letter-spacing="1.5" fill="{MUTED}">'
         f'<tspan fill="{GLOW}">●</tspan> {nl} LANGUAGES  ·  {nt} FRAMEWORKS, PLATFORMS AND TOOLS</text>',
         '<g mask="url(#m)">']
    speed = 24  # px per second, the same for both rows
    for r, row in enumerate(ROWS):
        y = 62 + r * 44
        parts, x, k = [], 0, 0
        for t, col in row:
            w, svgp = pill(x, 0, t, col, k); parts.append(svgp); x += w + gap; k += 1 if col else 0
        setw = x
        copies = -(-W // setw) + 1
        body = "".join(f'<g transform="translate({c*setw} 0)">{"".join(parts)}</g>' for c in range(copies))
        a, z = (0, -setw) if r % 2 == 0 else (-setw, 0)
        css.append(f"@keyframes row{r}{{from{{transform:translateX({a}px)}}to{{transform:translateX({z}px)}}}}")
        still = (20, -40, -10)[r]
        b.append(f'<g transform="translate({still} {y})"><g style="animation:row{r} {setw/speed:.1f}s linear infinite">{body}</g></g>')
    b.append('</g>')
    names = [t for row in ROWS for t, _ in row]
    return svg(W, H, "".join(b), "Tools I ship with: " + ", ".join(names) + ".", "".join(css))

# ==================================================================== CONTACT
def contact():
    W, H = 860, 120
    css = ("@keyframes type{0%{transform:scaleX(0)}35%,90%{transform:scaleX(1)}100%{transform:scaleX(1)}}"
           ".ty{transform-box:fill-box;transform-origin:left;animation:type 9s cubic-bezier(.4,0,.6,1) infinite}"
           "@keyframes ring{from{transform:scale(.6);opacity:.8}to{transform:scale(1.25);opacity:0}}.rg{transform-box:fill-box;transform-origin:center;animation:ring 2s ease-out infinite}")
    b = [f'<defs><linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="{SURF}"/><stop offset="1" stop-color="#1a1030"/></linearGradient>'
         f'<mask id="tm"><rect x="38" y="30" width="640" height="44" fill="#fff" class="ty"/></mask></defs>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="url(#bg)" stroke="{RAISED}"/>',
         f'<text x="40" y="62" font-size="27" font-weight="700" fill="{TEXT}" mask="url(#tm)">Open to full-time roles and freelance work.</text>',
         f'<text x="40" y="92" font-size="13.5" fill="{MUTED}">Every way to reach me is on links.t7sen.com.</text>',
         f'<g transform="translate(762 60)"><circle r="28" fill="none" stroke="{VIOLET}" class="rg"/><circle r="19" fill="{VIOLET}"/>'
         f'<path d="M-7 0h13m-5-5 5 5-5 5" stroke="{VOID}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>']
    return svg(W, H, "".join(b), "Open to full-time roles and freelance work. Every way to reach me is on links.t7sen.com.", css)


# ============================================================ TOOLS OPTIONS
LANGS4 = ["TypeScript", "C#", "Rust", "JavaScript"]
FRAMEWORKS = ["Next.js", "React", "Tailwind CSS", "three.js", "GSAP", "Tauri 2", "discord.js", "BepInEx 6", "HarmonyX"]
PLATFORMS = ["Cloudflare", "Durable Objects", "Vercel", "SQLite", "Twitch API"]
TESTING = ["Vitest", "Playwright"]
ALL_TOOLS = LANGS4 + FRAMEWORKS + PLATFORMS + TESTING
TOOLS_ALT = "Tools I ship with: " + ", ".join(ALL_TOOLS) + "."
def pw(t, col): return round(tw(t, 12.5) + (40 if col else 28))
def flow(items, x0, x1, y0, gap=8, rowh=36):
    out, x, y = [], x0, y0
    for t, col in items:
        w = pw(t, col)
        if x + w > x1 and x > x0: x, y = x0, y + rowh
        out.append((x, y, t, col)); x += w + gap
    return out, y + rowh
def head(W, H, title="TOOLS I SHIP WITH"):
    return [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{SURF}" stroke="{RAISED}"/>',
            f'<text x="32" y="40" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">{title}</text>']

def tools_columns():  # B: three labelled columns, a soft glow passing from pill to pill
    W = 860
    cols = [("LANGUAGES", [(t, LANG[t]) for t in LANGS4], 32, 228),
            ("FRAMEWORKS AND LIBRARIES", [(t, None) for t in FRAMEWORKS], 256, 580),
            ("PLATFORMS AND TESTING", [(t, None) for t in PLATFORMS + TESTING], 608, 828)]
    placed, bottom = [], 0
    for title, items, x0, x1 in cols:
        pl, yb = flow(items, x0, x1, 84); placed.append((title, x0, pl)); bottom = max(bottom, yb)
    H = bottom + 20
    n = sum(len(pl) for _, _, pl in placed); cyc = n * 1.1
    css = "@keyframes hot{0%%{opacity:0}3%%{opacity:1}8%%,100%%{opacity:0}}.hot{animation:hot %.1fs ease-in-out infinite;opacity:0}" % cyc
    b = head(W, H); k = 0
    for title, x0, pl in placed:
        b.append(f'<text x="{x0}" y="70" class="m" font-size="10.5" letter-spacing="1.2" fill="{MUTED}">{title}</text>')
        for x, y, t, col in pl:
            w, body = pill(x, y, t, col)
            b.append(f'<g class="in" style="animation-delay:{.1+k*.04:.2f}s">{body}'
                     f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="{VIOLET}" fill-opacity=".14" stroke="{GLOW}" class="hot" style="animation-delay:{k*1.1:.1f}s"/></g>')
            k += 1
    b.insert(1, f'<line x1="242" x2="242" y1="60" y2="{H-22}" stroke="{RAISED}"/><line x1="594" x2="594" y1="60" y2="{H-22}" stroke="{RAISED}"/>')
    return svg(W, H, "".join(b), TOOLS_ALT, css)

def tools_terminal():  # C: a terminal that types the command and prints the stack
    W, H, cw, fs = 860, 250, 7.8, 13
    rows = [("languages", [(t, LANG[t]) for t in LANGS4]),
            ("frameworks", [(t, None) for t in FRAMEWORKS[:6]]),
            ("", [(t, None) for t in FRAMEWORKS[6:]]),
            ("platforms", [(t, None) for t in PLATFORMS]),
            ("testing", [(t, None) for t in TESTING])]
    cmd = "t7sen --stack"
    css = ("@keyframes on{from{opacity:0}to{opacity:1}}@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}"
           ".bl{animation:blink 1.1s steps(1) infinite}")
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="#0B0B10" stroke="{RAISED}"/>',
         f'<path d="M14 .5H{W-14}A13.5 13.5 0 0 1 {W-.5} 14V34H.5V14A13.5 13.5 0 0 1 14 .5Z" fill="{SURF}"/><line x1="0" x2="{W}" y1="34" y2="34" stroke="{RAISED}"/>',
         '<circle cx="22" cy="17" r="5.5" fill="#FF5F57"/><circle cx="40" cy="17" r="5.5" fill="#FEBC2E"/><circle cx="58" cy="17" r="5.5" fill="#28C840"/>',
         f'<text x="{W/2}" y="21.5" text-anchor="middle" class="m" font-size="11.5" fill="{MUTED}">~/t7sen</text>']
    y = 66
    b.append(f'<text x="28" y="{y}" class="m" font-size="{fs}" fill="{GLOW}">$</text>')
    for i, ch in enumerate(cmd):
        if ch != " ":
            b.append(f'<text x="{28+2*cw+i*cw:.1f}" y="{y}" class="m" font-size="{fs}" fill="{TEXT}" style="animation:on .01s {.4+i*.07:.2f}s both">{esc(ch)}</text>')
    t0 = .4 + len(cmd) * .07 + .35
    for r, (label, items) in enumerate(rows):
        yy = y + 28 + r * 24
        parts, col_x = [], 28 + 14 * cw
        for t, col in items:
            parts.append(f'<text x="{col_x:.1f}" y="{yy}" class="m" font-size="{fs}" fill="{col or TEXT}">{esc(t)}</text>')
            col_x += (len(t) + 3) * cw
        b.append(f'<g style="animation:on .25s {t0+r*.18:.2f}s both"><text x="28" y="{yy}" class="m" font-size="{fs}" fill="{MUTED}">{label}</text>{"".join(parts)}</g>')
    yl = y + 28 + len(rows) * 24 + 8
    b.append(f'<g style="animation:on .01s {t0+len(rows)*.18+.2:.2f}s both"><text x="28" y="{yl}" class="m" font-size="{fs}" fill="{GLOW}">$</text>'
             f'<rect x="{28+2*cw:.1f}" y="{yl-11}" width="{cw:.1f}" height="14" fill="{TEXT}" class="bl"/></g>')
    return svg(W, H, "".join(b), TOOLS_ALT, css)

def tools_code():  # D: an editor tab, lines written one by one with a moving active line
    W, cw, fs, lh = 860, 7.8, 13, 23
    q = lambda xs: ", ".join(f'"{t}"' for t in xs)
    lines = ['export const stack = {',
             f'  languages: [{q(LANGS4)}],',
             f'  frameworks: [{q(FRAMEWORKS[:5])},',
             f'               {q(FRAMEWORKS[5:])}],',
             f'  platforms: [{q(PLATFORMS)}],',
             f'  testing: [{q(TESTING)}],',
             '} as const;']
    H = 56 + len(lines) * lh + 10
    import re as _re
    tok = _re.compile(r'"[^"]*"|\b(?:export|const|as)\b|\w+(?=:)|\w+|\s+|.')
    def color(t):
        if t.startswith('"'):
            name = t.strip('"'); return LANG.get(name, "#86EFAC")
        if t in ("export", "const", "as"): return "#C084FC"
        return None
    act = "".join(f"{k/len(lines)*60:.1f}%{{transform:translateY({k*lh}px)}}" for k in range(len(lines)))
    act += "60%,100%{transform:translateY(" + str((len(lines)-1)*lh) + "px)}"
    css = ("@keyframes on{from{opacity:0;transform:translateX(-4px)}to{opacity:1;transform:none}}"
           "@keyframes act{" + act + "}@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}.bl{animation:blink 1.1s steps(1) infinite}")
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="#0B0B10" stroke="{RAISED}"/>',
         f'<path d="M14 .5H{W-14}A13.5 13.5 0 0 1 {W-.5} 14V36H.5V14A13.5 13.5 0 0 1 14 .5Z" fill="{SURF}"/><line x1="0" x2="{W}" y1="36" y2="36" stroke="{RAISED}"/>',
         f'<rect x="12" y="8" width="104" height="29" rx="6" fill="#0B0B10"/><rect x="12" y="35" width="104" height="2" fill="#0B0B10"/>'
         f'<rect x="24" y="17" width="16" height="11" rx="2" fill="{LANG["TypeScript"]}"/><text x="32" y="25.5" text-anchor="middle" font-size="7.5" font-weight="700" fill="#fff">TS</text>'
         f'<text x="48" y="26" font-size="12" fill="{TEXT}">stack.ts</text>',
         f'<rect x="0" y="{56-16}" width="{W}" height="{lh}" fill="{VIOLET}" fill-opacity=".07" style="transform:translateY({(len(lines)-1)*lh}px);animation:act 6s step-end both"/>']
    for k, ln in enumerate(lines):
        yy = 56 + k * lh
        spans = []
        for m in tok.finditer(ln):
            t = m.group(0)
            c = color(t) or (TEXT if t[0].isalnum() else MUTED)
            if _re.fullmatch(r"\w+", t) and m.end() < len(ln) and ln[m.end()] == ":": c = "#7DD3FC"
            spans.append(f'<tspan fill="{c}">{esc(t)}</tspan>')
        b.append(f'<g style="animation:on .35s {.2+k*.5:.2f}s both"><text x="34" y="{yy}" text-anchor="end" class="m" font-size="{fs}" fill="{EDGE}">{k+1}</text>'
                 f'<text x="52" y="{yy}" class="m" font-size="{fs}" xml:space="preserve">{"".join(spans)}</text></g>')
    b[-1] = b[-1].replace('</text></g>', f'<tspan fill="{TEXT}" class="bl">▏</tspan></text></g>')
    return svg(W, H, "".join(b), TOOLS_ALT, css)

def tools_wave():  # E: one centred cloud of pills that breathes in a slow wave
    W = 860
    items = [(t, LANG.get(t)) for t in ALL_TOOLS]
    rows, cur, cw_ = [], [], 0
    for t, col in items:
        w = pw(t, col)
        if cur and cw_ + w > 760: rows.append((cur, cw_ - 8)); cur, cw_ = [], 0
        cur.append((t, col, w)); cw_ += w + 8
    rows.append((cur, cw_ - 8))
    H = 66 + len(rows) * 40 + 10
    css = "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}.bb{animation:bob 4.5s ease-in-out infinite}"
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{SURF}" stroke="{RAISED}"/>',
         f'<text x="{W/2}" y="42" text-anchor="middle" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">TOOLS I SHIP WITH</text>']
    for r, (row, rw) in enumerate(rows):
        x = (W - rw) / 2; y = 66 + r * 40
        for t, col, w in row:
            _, body = pill(round(x), y, t, col)
            b.append(f'<g class="bb" style="animation-delay:{-(x/W*4.5 + r*.6):.2f}s">{body}</g>')
            x += w + 8
    return svg(W, H, "".join(b), TOOLS_ALT, css)


# ============================================================ TOOLS OPTIONS, ROUND 2
BRAND = {"TypeScript": "#3178C6", "C#": "#9B4F96", "Rust": "#DEA584", "JavaScript": "#F1E05A", "Next.js": "#EDEDF2", "React": "#61DAFB",
         "Tailwind CSS": "#38BDF8", "three.js": "#EDEDF2", "GSAP": "#88CE02", "Tauri 2": "#FFC131", "discord.js": "#5865F2",
         "BepInEx 6": GLOW, "HarmonyX": GLOW, "Cloudflare": "#F38020", "Durable Objects": "#F38020", "Vercel": "#EDEDF2",
         "SQLite": "#3B9BD9", "Twitch API": "#9146FF", "Vitest": "#FCC72B", "Playwright": "#2EAD33"}
MONO = {"TypeScript": "TS", "C#": "C#", "Rust": "Rs", "JavaScript": "JS", "Next.js": "N", "React": "Re", "Tailwind CSS": "Tw",
        "three.js": "3", "GSAP": "GS", "Tauri 2": "Ta", "discord.js": "dj", "BepInEx 6": "BE", "HarmonyX": "HX", "Cloudflare": "CF",
        "Durable Objects": "DO", "Vercel": "▲", "SQLite": "SQ", "Twitch API": "TV", "Vitest": "Vi", "Playwright": "PW"}
ORDER = ["TypeScript", "Next.js", "React", "C#", "Tailwind CSS", "Rust", "three.js", "GSAP", "Tauri 2", "JavaScript",
         "discord.js", "Durable Objects", "BepInEx 6", "Cloudflare", "SQLite", "Vercel", "HarmonyX", "Vitest", "Twitch API", "Playwright"]

def tools_tiles():  # B: a row of app-style tiles drifting past
    W, H, tw_, th, gap = 860, 172, 96, 92, 12
    def tile(x, t):
        c = BRAND[t]
        return (f'<rect x="{x}" y="0" width="{tw_}" height="{th}" rx="14" fill="{RAISED}" fill-opacity=".55" stroke="{EDGE}" stroke-opacity=".35"/>'
                f'<rect x="{x+tw_/2-19}" y="12" width="38" height="38" rx="10" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".55"/>'
                f'<text x="{x+tw_/2}" y="36.5" text-anchor="middle" font-size="14" font-weight="800" fill="{c}">{esc(MONO[t])}</text>'
                f'<text x="{x+tw_/2}" y="74" text-anchor="middle" font-size="11.5" fill="{TEXT}" fill-opacity=".9">{esc(t)}</text>')
    setw = len(ORDER) * (tw_ + gap)
    body = "".join(tile(k * (tw_ + gap) + c * setw, t) for c in range(2) for k, t in enumerate(ORDER))
    css = "@keyframes tl{from{transform:translateX(0)}to{transform:translateX(-%dpx)}}" % setw
    b = [f'<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
         f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>'] + head(W, H) + \
        [f'<g mask="url(#m)"><g transform="translate(24 60)"><g style="animation:tl 70s linear infinite">{body}</g></g></g>']
    return svg(W, H, "".join(b), TOOLS_ALT, css)

def tools_coverflow():  # C: one row passing a spotlight in the middle, where each pill grows and lights up
    W, H, n, dur, start, travel = 860, 140, len(ORDER), 60, 1830, 2800
    css = ("@keyframes cf{0%{transform:translateX(1830px) scale(.92);opacity:.6}40%{transform:translateX(710px) scale(.95);opacity:.7}"
           "50%{transform:translateX(430px) scale(1.25);opacity:1}60%{transform:translateX(150px) scale(.95);opacity:.7}100%{transform:translateX(-970px) scale(.92);opacity:.6}}")
    b = [f'<defs><radialGradient id="spot" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".22"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient></defs>'] + head(W, H)
    b.append(f'<ellipse cx="430" cy="92" rx="170" ry="40" fill="url(#spot)"/>')
    for i, t in enumerate(ORDER):
        col = LANG.get(t)
        w = pw(t, col)
        _, body = pill(round(-w / 2), -14, t, col)
        prog = i / n
        x0 = start - travel * prog
        s0 = 1.25 if abs(x0 - 430) < 60 else .92
        b.append(f'<g transform="translate(0 92)"><g style="transform:translateX({x0:.0f}px) scale({s0});animation:cf {dur}s linear {-prog*dur:.2f}s infinite">{body}</g></g>')
    return svg(W, H, "".join(b), TOOLS_ALT, css)

def tools_tape():  # D: two tape strips crossing the panel, scrolling opposite ways
    W, H = 860, 230
    items = ORDER
    def strip(r, fill, ink, ang, dur, rev):
        txt = "   ✦   ".join(items) + "   ✦   "
        L = round(tw(txt, 15) * 1.06)
        copies = "".join(f'<text x="{k*L}" y="0" font-size="15" font-weight="700" letter-spacing=".5" fill="{ink}" textLength="{L}" lengthAdjust="spacing" xml:space="preserve">{esc(txt)}</text>' for k in range(3))
        a, z = (0, -L) if not rev else (-L, 0)
        css = "@keyframes tp%d{from{transform:translateX(%dpx)}to{transform:translateX(%dpx)}}" % (r, a, z)
        g = (f'<g transform="rotate({ang} 430 136)"><rect x="-80" y="114" width="1020" height="44" fill="{fill}"/>'
             f'<g transform="translate(-60 141)"><g style="animation:tp{r} {dur}s linear infinite">{copies}</g></g></g>')
        return css, g
    c1, g1 = strip(0, RAISED, TEXT, 6, 70, False)
    c2, g2 = strip(1, VIOLET, VOID, -6, 80, True)
    b = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>'] + head(W, H) + [f'<g clip-path="url(#c)">{g1}{g2}</g>']
    return svg(W, H, "".join(b), TOOLS_ALT, c1 + c2)

def tools_typer():  # E: "I ship with ..." where the last word types itself, one tool at a time
    W, H, fs = 860, 150, 30
    cw = fs * .6; n = len(ORDER); win = 2.3; dur = n * win
    lead = "I ship with"
    x0 = 40 + tw(lead, fs) + 8
    y = 102
    css = ["@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}"]
    car = ["0%{transform:translateX(0)}"]
    b = [f'<defs>']
    for i, t in enumerate(ORDER):
        L = len(t); s0 = i / n * 100; w = 100 / n
        kf = (f"0%{{transform:scaleX(0)}}{s0:.3f}%{{transform:scaleX(0);animation-timing-function:steps({L},end)}}"
              f"{s0+.38*w:.3f}%{{transform:scaleX(1)}}{s0+.8*w:.3f}%{{transform:scaleX(1);animation-timing-function:steps({L},end)}}"
              f"{s0+.97*w:.3f}%{{transform:scaleX(0)}}100%{{transform:scaleX(0)}}")
        css.append(f"@keyframes w{i}{{{kf}}}")
        car.append(f"{s0:.3f}%{{transform:translateX(0);animation-timing-function:steps({L},end)}}{s0+.38*w:.3f}%{{transform:translateX({L*cw:.1f}px)}}"
                   f"{s0+.8*w:.3f}%{{transform:translateX({L*cw:.1f}px);animation-timing-function:steps({L},end)}}{s0+.97*w:.3f}%{{transform:translateX(0)}}")
        b.append(f'<mask id="k{i}"><rect x="{x0:.1f}" y="{y-fs}" width="{L*cw:.1f}" height="{fs*1.4}" fill="#fff" '
                 f'style="transform-box:fill-box;transform-origin:left;transform:scaleX({1 if i == 0 else 0});animation:w{i} {dur:.1f}s infinite"/></mask>')
    css.append("@keyframes car{" + "".join(car) + "100%{transform:translateX(0)}}")
    b.append('</defs>')
    b += head(W, H)
    b.append(f'<text x="40" y="{y}" font-size="{fs}" font-weight="700" fill="{TEXT}">{lead}</text>')
    for i, t in enumerate(ORDER):
        b.append(f'<text x="{x0:.1f}" y="{y}" class="m" font-size="{fs}" font-weight="700" fill="{BRAND[t]}" textLength="{len(t)*cw:.1f}" lengthAdjust="spacing" mask="url(#k{i})">{esc(t)}</text>')
    b.append(f'<g style="transform:translateX({len(ORDER[0])*cw:.1f}px);animation:car {dur:.1f}s infinite"><rect x="{x0+3:.1f}" y="{y-fs*.78:.1f}" width="3" height="{fs*.95:.1f}" fill="{GLOW}" style="animation:blink 1s steps(1) infinite"/></g>')
    b.append(f'<text x="40" y="{H-22}" font-size="12.5" fill="{MUTED}">{len(ORDER)} tools across web, games, desktop, mods and bots</text>')
    return svg(W, H, "".join(b), TOOLS_ALT, "".join(css))


# ============================================================ SECTION EXAMPLES (round 8, not on the page yet)
def panel(W, H, title, right=""):
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{SURF}" stroke="{RAISED}"/>',
         f'<defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x="40" y=".5" width="{W-80}" height="1" fill="url(#hl)"/>',
         f'<text x="32" y="42" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">{title}</text>']
    if right: b.append(f'<text x="{W-32}" y="42" text-anchor="end" class="m" font-size="11" letter-spacing="1.5" fill="{MUTED}">{right}</text>')
    return b
def clip(t, n): return t if len(t) <= n else t[:n-1].rstrip() + "…"

WEEKS = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,25,67,0,0,0,18,25,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,10,71,4,0,0,119,5,30,42,11]
def sec_activity():
    W, H = 860, 250
    b = panel(W, H, "ACTIVITY · LAST 12 MONTHS", "UPDATED DAILY BY A GITHUB ACTION")
    x0, base, bw, top = 32, 196, 7, 96
    mx = max(WEEKS)
    css = ["@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}"
           ".bar{transform-box:fill-box;transform-origin:bottom;animation:grow 1.2s cubic-bezier(.2,.8,.2,1) both}"
           "@keyframes scan{0%{transform:translateX(0);opacity:0}8%,92%{opacity:1}100%{transform:translateX(472px);opacity:0}}"
           ".scan{animation:scan 6s linear infinite}"]
    for i, v in enumerate(WEEKS):
        x = x0 + i * 9
        b.append(f'<rect x="{x}" y="{base-3}" width="{bw}" height="3" rx="1.5" fill="{RAISED}"/>')
        if v:
            h = max(6, (base - top) * v / mx)
            b.append(f'<rect x="{x}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="2" fill="{VIOLET}" fill-opacity="{.45 + .55*v/mx:.2f}" class="bar" style="animation-delay:{i*.02:.2f}s"/>')
    b.append(f'<rect x="{x0}" y="{top-6}" width="2" height="{base-top+6}" fill="{GLOW}" fill-opacity=".5" class="scan"/>')
    for lab, wk in [("JAN", 4), ("APR", 17), ("JUL", 30), ("OCT", 43)]:
        b.append(f'<text x="{x0 + wk*9}" y="{base+18}" class="m" font-size="10" fill="{MUTED}">{lab}</text>')
    b.append(f'<text x="32" y="78" font-size="26" font-weight="700" fill="{TEXT}">437 <tspan font-size="13" font-weight="400" fill="{MUTED}">contributions in the last year</tspan></text>')
    lx = 540
    b.append(f'<line x1="{lx-20}" y1="64" x2="{lx-20}" y2="{H-28}" stroke="{RAISED}"/>')
    b.append(f'<text x="{lx}" y="76" class="m" font-size="10.5" letter-spacing="2" fill="{MUTED}">LATEST COMMITS</text>')
    rows = [("fm-t7ui", "Dec 10", "docs: short README with an animated banner"),
            ("coup-online", "Dec 7", "chore(deps): update @cloudflare/workers-types"),
            ("portfolio", "Nov 17", "docs: record P5 and its gate runs")]
    for i, (repo, d, msg) in enumerate(rows):
        y = 106 + i * 42
        b.append(f'<g class="in" style="animation-delay:{.4+i*.2:.1f}s"><text x="{lx}" y="{y}" class="m" font-size="12" font-weight="700" fill="{TEXT}">{repo}'
                 f'<tspan fill="{MUTED}" font-weight="400">  ·  {d}</tspan></text>'
                 f'<text x="{lx}" y="{y+17}" font-size="12" fill="{MUTED}">{esc(clip(msg, 44))}</text></g>')
    return svg(W, H, "".join(b), "Activity over the last 12 months: 437 contributions, and the latest commits.", "".join(css))

def sec_now():
    W, H = 860, 214
    b = panel(W, H, "NOW BUILDING", "UPDATED DEC 2026")
    css = ("@keyframes pulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6);opacity:0}}"
           ".pl{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}"
           "@keyframes fill{from{transform:scaleX(0)}}.fl{transform-box:fill-box;transform-origin:left;animation:fill 1.6s cubic-bezier(.2,.8,.2,1) both}")
    rows = [("t7sen.com v2", "A particle field on the GPU that re-forms into each project.", "Out in 2027", AMBER),
            ("T7UI", "Beta 2 is out. Numbers where Football Manager 27 shows words.", "Beta 2 · Dec 9", VIOLET),
            ("Coup Online", "The bluffing card game, online in real time.", "In development", AMBER)]
    for i, (name, line, tag, col) in enumerate(rows):
        y = 70 + i * 46
        b.append(f'<rect x="24" y="{y}" width="{W-48}" height="38" rx="10" fill="{RAISED}" fill-opacity=".45"/>')
        b.append(f'<circle cx="46" cy="{y+19}" r="4" fill="{col}"/><circle cx="46" cy="{y+19}" r="4" fill="{col}" class="pl" style="animation-delay:{i*.6}s"/>')
        b.append(f'<text x="64" y="{y+24}" font-size="14" font-weight="700" fill="{TEXT}">{esc(name)}</text>')
        b.append(f'<text x="190" y="{y+24}" font-size="13" fill="{MUTED}">{esc(line)}</text>')
        tw_ = tw(tag, 11.5) + 24
        b.append(f'<rect x="{W-40-tw_:.0f}" y="{y+8}" width="{tw_:.0f}" height="22" rx="11" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".5"/>'
                 f'<text x="{W-40-tw_/2:.0f}" y="{y+23}" text-anchor="middle" font-size="11.5" fill="{col}">{esc(tag)}</text>')
    return svg(W, H, "".join(b), "Now building: t7sen.com v2, T7UI beta 2 and Coup Online.", css)

def sec_process():
    W, H = 860, 200
    b = panel(W, H, "HOW I WORK")
    steps = [("01", "Talk", "You tell me what you need."), ("02", "Plan", "Scope, stack and a quote."),
             ("03", "Build", "Previews you can click as I go."), ("04", "Ship", "Live, documented, handed over.")]
    xs = [32 + i * 206 for i in range(4)]
    css = ("@keyframes run{0%{transform:translateX(0)}100%{transform:translateX(618px)}}.run{animation:run 6s cubic-bezier(.65,0,.35,1) infinite}"
           + "".join(f"@keyframes s{i}{{0%,{i*25+2}%{{fill:{RAISED}}}{i*25+6}%,94%{{fill:{VIOLET}}}100%{{fill:{RAISED}}}}}.s{i}{{animation:s{i} 6s linear infinite}}" for i in range(4)))
    b.append(f'<line x1="{xs[0]+14}" y1="84" x2="{xs[3]+14}" y2="84" stroke="{EDGE}" stroke-opacity=".5" stroke-dasharray="3 5"/>')
    b.append(f'<circle cx="{xs[0]+14}" cy="84" r="3" fill="{GLOW}" class="run"/>')
    for i, (n, t, d) in enumerate(steps):
        x = xs[i]
        b.append(f'<circle cx="{x+14}" cy="84" r="14" fill="{RAISED}" stroke="{VIOLET}" stroke-opacity=".6" class="s{i}"/>')
        b.append(f'<text x="{x+14}" y="88.5" text-anchor="middle" class="m" font-size="11" font-weight="700" fill="{TEXT}">{n}</text>')
        b.append(f'<text x="{x}" y="132" font-size="16" font-weight="700" fill="{TEXT}">{t}</text>')
        b.append(f'<text x="{x}" y="156" font-size="12.5" fill="{MUTED}">{esc(d)}</text>')
    return svg(W, H, "".join(b), "How I work: talk, plan, build, ship.", css)

def sec_releases():
    W, H = 860, 170
    b = panel(W, H, "LATEST RELEASES", "FROM GITHUB RELEASES · UPDATED DAILY")
    css = ("@keyframes shine{0%,70%{transform:translateX(-60px)}100%{transform:translateX(120px)}}.sh{animation:shine 4s ease-in-out infinite}")
    rows = [("T7UI", "v1.0.0-beta.2", "Pre-release", "Dec 9, 2026", True), ("T7UI", "v1.0.0-beta.1", "Pre-release", "Nov 29, 2026", False)]
    for i, (name, tag, kind, d, new) in enumerate(rows):
        y = 64 + i * 46
        b.append(f'<rect x="24" y="{y}" width="{W-48}" height="38" rx="10" fill="{RAISED}" fill-opacity=".45"/>')
        b.append(f'<text x="44" y="{y+24}" font-size="14" font-weight="700" fill="{TEXT}">{name}</text>')
        b.append(f'<defs><clipPath id="tc{i}"><rect x="104" y="{y+8}" width="112" height="22" rx="11"/></clipPath></defs>'
                 f'<rect x="104" y="{y+8}" width="112" height="22" rx="11" fill="{VIOLET}" fill-opacity=".14" stroke="{VIOLET}" stroke-opacity=".55"/>'
                 f'<text x="160" y="{y+23}" text-anchor="middle" class="m" font-size="11" fill="{GLOW}">{tag}</text>')
        if new:
            b.append(f'<g clip-path="url(#tc{i})"><rect x="104" y="{y+8}" width="30" height="22" fill="#fff" fill-opacity=".18" transform="skewX(-20)" class="sh"/></g>')
            b.append(f'<text x="232" y="{y+23}" class="m" font-size="10" letter-spacing="1.5" fill="{GREEN}">NEW</text>')
        b.append(f'<text x="290" y="{y+24}" font-size="12.5" fill="{MUTED}">{kind}</text>')
        b.append(f'<text x="{W-44}" y="{y+24}" text-anchor="end" class="m" font-size="12" fill="{MUTED}">{d}</text>')
    return svg(W, H, "".join(b), "Latest releases: T7UI v1.0.0-beta.2 and v1.0.0-beta.1.", css)

def sec_services():
    W, H = 860, 268
    b = panel(W, H, "WHAT I CAN BUILD", "EACH ONE BACKED BY A SHIPPED PROJECT")
    tiles = [("Web apps and sites", "ArcheLab · t7sen-url", BLUE), ("Real-time multiplayer", "Coup Online", AMBER),
             ("Desktop apps", "ResSwap", LANG["Rust"]), ("Discord bots", "Leviathan · SystemSeven", "#5865F2"),
             ("Game mods", "T7UI", GREEN), ("3D on the web", "t7sen.com v2", VIOLET)]
    tw_, th = 254, 86
    css = "".join(f"@keyframes h{i}{{0%,{i*16.6:.1f}%{{stroke-opacity:.25}}{i*16.6+3:.1f}%,{i*16.6+14:.1f}%{{stroke-opacity:.9}}{i*16.6+17:.1f}%,100%{{stroke-opacity:.25}}}}.h{i}{{animation:h{i} 9s linear infinite}}" for i in range(6))
    for i, (t, proof, col) in enumerate(tiles):
        x = 24 + (i % 3) * (tw_ + 15); y = 64 + (i // 3) * (th + 14)
        b.append(f'<rect x="{x}" y="{y}" width="{tw_}" height="{th}" rx="12" fill="{RAISED}" fill-opacity=".45" stroke="{col}" stroke-opacity=".25" class="h{i}"/>')
        b.append(f'<rect x="{x+16}" y="{y+18}" width="4" height="20" rx="2" fill="{col}"/>')
        b.append(f'<text x="{x+30}" y="{y+33}" font-size="15" font-weight="700" fill="{TEXT}">{t}</text>')
        b.append(f'<text x="{x+16}" y="{y+64}" class="m" font-size="11" fill="{MUTED}">PROOF  <tspan fill="{TEXT}">{esc(proof)}</tspan></text>')
    return svg(W, H, "".join(b), "What I can build: web apps, real-time multiplayer, desktop apps, Discord bots, game mods and 3D on the web.", css)

def sec_status():
    W, H = 860, 170
    b = panel(W, H, "LIVE SITES", "CHECKED EVERY 6 HOURS BY A GITHUB ACTION")
    css = ("@keyframes pulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6);opacity:0}}"
           ".pl{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}")
    sites = [("t7sen.com", "343 ms"), ("arche-lab.tech", "934 ms"), ("links.t7sen.com", "830 ms")]
    cw = 254
    for i, (host, ms) in enumerate(sites):
        x = 24 + i * (cw + 15)
        b.append(f'<rect x="{x}" y="64" width="{cw}" height="80" rx="12" fill="{RAISED}" fill-opacity=".45"/>')
        b.append(f'<circle cx="{x+22}" cy="88" r="4.5" fill="{GREEN}"/><circle cx="{x+22}" cy="88" r="4.5" fill="{GREEN}" class="pl" style="animation-delay:{i*.5}s"/>')
        b.append(f'<text x="{x+36}" y="93" class="m" font-size="11" letter-spacing="1.5" fill="{GREEN}">UP</text>')
        b.append(f'<text x="{x+cw-18}" y="93" text-anchor="end" class="m" font-size="11" fill="{MUTED}">{ms}</text>')
        b.append(f'<text x="{x+18}" y="126" font-size="16" font-weight="700" fill="{TEXT}">{host}</text>')
    return svg(W, H, "".join(b), "Live sites: t7sen.com, arche-lab.tech and links.t7sen.com are up.", css)

def sec_timeline():
    W, H = 860, 210
    b = panel(W, H, "WHAT I'VE SHIPPED, AND WHEN", "MONTH EACH REPO STARTED")
    pts = [("Aug 2025", "Leviathan", 0), ("Dec 2025", "t7sen.com v1", 4), ("Apr 2026", "t7sen-url", 8), ("May 2026", "Coup Online", 9),
           ("Aug 2026", "SystemSeven", 12), ("Oct 2026", "ArcheLab", 14), ("Nov 2026", "ResSwap · T7UI · v2", 15)]
    x0, x1, y = 48, 812, 116
    X = lambda m: x0 + (x1 - x0) * m / 16
    css = ["@keyframes draw{from{stroke-dashoffset:764}to{stroke-dashoffset:0}}.ln{stroke-dasharray:764;animation:draw 3s cubic-bezier(.4,0,.2,1) both}"
           "@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}.pp{transform-box:fill-box;transform-origin:center;animation:pop .5s cubic-bezier(.3,1.6,.5,1) both}"
           "@keyframes cm{0%{transform:translateX(0);opacity:0}10%,90%{opacity:1}100%{transform:translateX(764px);opacity:0}}.cm{animation:cm 5s linear 3s infinite;opacity:0}"]
    b.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{EDGE}" stroke-opacity=".55" class="ln"/>')
    b.append(f'<circle cx="{x0}" cy="{y}" r="2.5" fill="#fff" class="cm"/>')
    for i, (d, name, m) in enumerate(pts):
        x = X(m); up = (True, False, True, False, True, True, False)[i]
        dl = 3 * m / 16
        b.append(f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{VIOLET}" class="pp" style="animation-delay:{dl:.2f}s"/>')
        ty1, ty2 = (y - 34, y - 18) if up else (y + 30, y + 46)
        anchor = "start" if i == 0 else ("end" if i == len(pts) - 1 else "middle")
        b.append(f'<g class="in" style="animation-delay:{dl:.2f}s"><text x="{x:.1f}" y="{ty1}" text-anchor="{anchor}" class="m" font-size="10" fill="{MUTED}">{d.upper()}</text>'
                 f'<text x="{x:.1f}" y="{ty2}" text-anchor="{anchor}" font-size="13" font-weight="700" fill="{TEXT}">{esc(name)}</text></g>')
    return svg(W, H, "".join(b), "Timeline of shipped projects from August 2025 to November 2026.", "".join(css))


# ---- timeline redesigns (round 9)
MON = ["AUG", "SEP", "OCT", "NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]  # Aug 2025 .. Dec 2026
LANES = [  # name, first month, last month (index into MON), color, still active
    ("Leviathan", 0, 0, LANG["TypeScript"], False), ("t7sen.com v1", 3, 15, LANG["TypeScript"], False),
    ("t7sen-url", 8, 15, LANG["TypeScript"], False), ("Coup Online", 9, 16, AMBER, True),
    ("SystemSeven", 12, 12, "#5865F2", False), ("ArcheLab", 14, 14, BLUE, False),
    ("t7sen.com v2", 15, 15, VIOLET, False), ("ResSwap", 15, 15, LANG["Rust"], False), ("T7UI", 15, 16, GREEN, True)]
def tl_lanes():  # A: one lane per project, a bar from first to latest commit
    W, rh = 860, 24
    top = 70; H = top + len(LANES) * rh + 50
    gx0, gx1 = 178, 828; mw = (gx1 - gx0) / len(MON)
    b = panel(W, H, "WHAT I'VE SHIPPED, AND WHEN", "FIRST TO LATEST COMMIT")
    css = ["@keyframes gr{from{transform:scaleX(0)}to{transform:scaleX(1)}}.gr{transform-box:fill-box;transform-origin:left;animation:gr 1s cubic-bezier(.2,.8,.2,1) both}"
           "@keyframes pulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6);opacity:0}}.pl{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}"
           + "@keyframes sw{0%{transform:translateX(0);opacity:0}6%,94%{opacity:1}100%{transform:translateX(" + str(gx1 - gx0) + "px);opacity:0}}.swp{animation:sw 7s linear 1.5s infinite;opacity:0}"]
    yb = top + len(LANES) * rh
    for i, m in enumerate(MON):
        x = gx0 + i * mw
        if i == 5:  # the year boundary
            b.append(f'<line x1="{x:.1f}" y1="{top-6}" x2="{x:.1f}" y2="{yb}" stroke="{EDGE}" stroke-opacity=".5" stroke-dasharray="2 4"/>')
            b.append(f'<text x="{x+4:.1f}" y="{top-10}" class="m" font-size="9.5" fill="{MUTED}">2026</text>')
        if i % 3 == 0:
            b.append(f'<line x1="{x:.1f}" y1="{top-6}" x2="{x:.1f}" y2="{yb}" stroke="{RAISED}" stroke-opacity=".8"/>')
            b.append(f'<text x="{x+2:.1f}" y="{yb+18}" class="m" font-size="9.5" fill="{MUTED}">{m}</text>')
    b.append(f'<text x="{gx0+4}" y="{top-10}" class="m" font-size="9.5" fill="{MUTED}">2025</text>')
    for i, (name, a, z, col, live) in enumerate(LANES):
        y = top + i * rh
        b.append(f'<text x="32" y="{y+15}" font-size="12.5" font-weight="600" fill="{TEXT}">{esc(name)}</text>')
        x0 = gx0 + a * mw + 2; w = (z - a + 1) * mw - 4
        if live: w -= mw * .45
        b.append(f'<rect x="{x0:.1f}" y="{y+5}" width="{w:.1f}" height="12" rx="6" fill="{col}" fill-opacity=".8" class="gr" style="animation-delay:{.15+i*.12:.2f}s"/>')
        if live:
            ex = x0 + w + 6
            b.append(f'<circle cx="{ex:.1f}" cy="{y+11}" r="3.5" fill="{col}"/><circle cx="{ex:.1f}" cy="{y+11}" r="3.5" fill="{col}" class="pl"/>')
    b.append(f'<rect x="{gx0}" y="{top-6}" width="1.5" height="{yb-top+6}" fill="{GLOW}" fill-opacity=".55" class="swp"/>')
    b.append(f'<g transform="translate({W-32} {H-14})"><circle cx="-130" cy="-3.5" r="3.5" fill="{GREEN}"/>'
             f'<text x="0" y="0" text-anchor="end" class="m" font-size="9.5" fill="{MUTED}">STILL GETTING COMMITS</text></g>')
    return svg(W, H, "".join(b), "Timeline: Leviathan, t7sen.com v1, t7sen-url, Coup Online, SystemSeven, ArcheLab, t7sen.com v2, ResSwap and T7UI, from August 2025 to December 2026.", "".join(css))

def tl_orbit():  # B: projects as planets along an arc, a comet running the arc
    W, H = 860, 250
    b = panel(W, H, "WHAT I'VE SHIPPED, AND WHEN", "MONTH EACH REPO STARTED")
    P0, C1, P2 = (60, 214), (430, 10), (800, 214)
    path = f"M{P0[0]} {P0[1]} Q{C1[0]} {C1[1]} {P2[0]} {P2[1]}"
    def at(t): return ((1-t)**2*P0[0] + 2*(1-t)*t*C1[0] + t*t*P2[0], (1-t)**2*P0[1] + 2*(1-t)*t*C1[1] + t*t*P2[1])
    css = ("@keyframes dr{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}.dr{stroke-dasharray:1000;animation:dr 3s cubic-bezier(.4,0,.2,1) both}"
           f"@keyframes cm{{0%{{offset-distance:0%;opacity:0}}8%,92%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}.cm{{offset-path:path('{path}');animation:cm 6s linear 3s infinite;opacity:0}}"
           "@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}.pp{transform-box:fill-box;transform-origin:center;animation:pop .5s cubic-bezier(.3,1.6,.5,1) both}")
    b.append(f'<path d="{path}" fill="none" stroke="{EDGE}" stroke-opacity=".6" stroke-dasharray="1000" class="dr"/>')
    b.append(f'<circle r="3" fill="#fff" class="cm"/>')
    pts = [("AUG 2025", "Leviathan", 0, LANG["TypeScript"]), ("DEC 2025", "t7sen.com v1", 4, LANG["TypeScript"]),
           ("APR 2026", "t7sen-url", 8, LANG["TypeScript"]), ("MAY 2026", "Coup Online", 9, AMBER), ("AUG 2026", "SystemSeven", 12, "#5865F2"),
           ("OCT 2026", "ArcheLab", 14, BLUE), ("NOV 2026", "ResSwap · T7UI · v2", 15, VIOLET)]
    side = [1, 1, 1, -1, 1, 1, -1]  # 1 = label outside (above) the arc, -1 = inside
    for i, (d, name, m, col) in enumerate(pts):
        t = .04 + .92 * m / 15; x, y = at(t)
        dl = 3 * t
        r = 7 if i == len(pts) - 1 else 5.5
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+5}" fill="{col}" fill-opacity=".15" class="pp" style="animation-delay:{dl:.2f}s"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" class="pp" style="animation-delay:{dl:.2f}s"/>')
        anchor = "end" if x > 640 else ("start" if x < 220 else "middle")
        dx = {"end": -14, "start": 14, "middle": 0}[anchor]
        if side[i] == 1: ty = y - 30 if anchor == "middle" else y - 10
        else: ty = y + 30
        if anchor != "middle" and side[i] == 1: dx = 14 if anchor == "start" else -14
        b.append(f'<g class="in" style="animation-delay:{dl:.2f}s"><text x="{x+dx:.1f}" y="{ty-15:.1f}" text-anchor="{anchor}" class="m" font-size="9.5" fill="{MUTED}">{d}</text>'
                 f'<text x="{x+dx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="13" font-weight="700" fill="{TEXT}">{esc(name)}</text></g>')
    return svg(W, H, "".join(b), "Timeline of shipped projects from August 2025 to November 2026.", css)

def tl_cards():  # C: a row of small dated cards on a rail, a light passing along it
    W, H = 860, 196
    b = panel(W, H, "WHAT I'VE SHIPPED, AND WHEN", "MONTH EACH REPO STARTED")
    pts = [("AUG 2025", "Leviathan", "Discord bot", LANG["TypeScript"]), ("DEC 2025", "t7sen.com v1", "Website", LANG["TypeScript"]),
           ("APR 2026", "t7sen-url", "Link page", LANG["TypeScript"]), ("MAY 2026", "Coup Online", "Card game", AMBER),
           ("AUG 2026", "SystemSeven", "Discord bot", "#5865F2"), ("OCT 2026", "ArcheLab", "Fan tools", BLUE),
           ("NOV 2026", "ResSwap", "Tray app", LANG["Rust"]), ("NOV 2026", "T7UI", "Game mod", GREEN), ("NOV 2026", "t7sen.com v2", "3D site", VIOLET)]
    n = len(pts); gap = 8; cw = (W - 48 - gap * (n - 1)) / n
    rail = 86
    css = ("@keyframes lit{0%,100%{fill-opacity:.35}50%{fill-opacity:1}}"
           + "".join(f".c{i}{{animation:lit 9s ease-in-out {i*1-9:.1f}s infinite}}" for i in range(n))
           + "@keyframes run{from{transform:translateX(0)}to{transform:translateX(" + str(W - 48) + "px)}}.rn{animation:run 9s linear infinite}")
    b.append(f'<line x1="24" y1="{rail}" x2="{W-24}" y2="{rail}" stroke="{EDGE}" stroke-opacity=".5"/>')
    b.append(f'<rect x="24" y="{rail-1}" width="40" height="2" fill="{GLOW}" class="rn"/>')
    for i, (d, name, kind, col) in enumerate(pts):
        x = 24 + i * (cw + gap); cx = x + cw / 2
        b.append(f'<circle cx="{cx:.1f}" cy="{rail}" r="4" fill="{col}" class="c{i}"/>')
        b.append(f'<text x="{cx:.1f}" y="{rail-14}" text-anchor="middle" class="m" font-size="9" fill="{MUTED}">{d}</text>')
        b.append(f'<rect x="{x:.1f}" y="{rail+16}" width="{cw:.1f}" height="62" rx="10" fill="{RAISED}" fill-opacity=".5" stroke="{col}" stroke-opacity=".3"/>'
                 f'<rect x="{x:.1f}" y="{rail+16}" width="{cw:.1f}" height="3" rx="1.5" fill="{col}" class="c{i}"/>')
        b.append(f'<text x="{cx:.1f}" y="{rail+44}" text-anchor="middle" font-size="12" font-weight="700" fill="{TEXT}">{esc(name)}</text>'
                 f'<text x="{cx:.1f}" y="{rail+62}" text-anchor="middle" font-size="10.5" fill="{MUTED}">{kind}</text>')
    return svg(W, H, "".join(b), "Timeline of shipped projects from August 2025 to November 2026.", css)


def sec_title(title, right=""):  # a section title in the same style as the panel titles, with no box
    W, H = 860, 48
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{SURF}" stroke="{RAISED}"/>',
         f'<defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x="40" y=".5" width="{W-80}" height="1" fill="url(#hl)"/>',
         f'<text x="32" y="29" class="m" font-size="12" letter-spacing="3" fill="{GLOW}">{esc(title)}</text>']
    if right: b.append(f'<text x="{W-32}" y="29" text-anchor="end" class="m" font-size="11" letter-spacing="1.5" fill="{MUTED}">{esc(right)}</text>')
    return svg(W, H, "".join(b), title.capitalize())

files = {"hero.svg": hero(), "stack.svg": stack(), "contact.svg": contact(),
         "stack-b.svg": tools_tiles(), "stack-c.svg": tools_coverflow(), "stack-d.svg": tools_tape(), "stack-e.svg": tools_typer(),
         "sec-activity.svg": sec_activity(), "sec-now.svg": sec_now(), "sec-process.svg": sec_process(), "sec-releases.svg": sec_releases(),
         "sec-services.svg": sec_services(), "sec-status.svg": sec_status(), "sec-timeline.svg": sec_timeline(),
         "built.svg": sec_title("THINGS I'VE BUILT", f"{len(CARDS)} PROJECTS"), "now.svg": sec_now(), "build.svg": sec_services(), "timeline.svg": tl_lanes(), "activity.svg": sec_activity(),
         "tl-a.svg": tl_lanes(), "tl-b.svg": tl_orbit(), "tl-c.svg": tl_cards()}
for i, c in enumerate(CARDS):
    files[f'card-{c["slug"]}.svg'] = card(c, i)

# README draft (images referenced from ./assets)
def card_md(c):
    img = f'<img src="./assets/card-{c["slug"]}.svg" width="400" alt="{esc(c["name"])}: {esc(c["text"])}">'
    return f'<a href="{c["href"] or "https://github.com/T7SEN?tab=repositories"}">{img}</a>'
pairs = "\n".join(card_md(c) for c in CARDS)
readme = f'''<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/pages/about.md"><img src="./assets/hero.svg" width="100%" alt="T7SEN, software developer in Saudi Arabia. I build web apps, an online card game, a Windows tray app, a Football Manager mod and Discord bots."></a>
</p>

<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/pages/now.md"><img src="./assets/now.svg" width="100%" alt="Now building: t7sen.com v2, a particle field on the GPU, out in 2027. T7UI, beta 2 out December 9. Coup Online, in development."></a>
</p>

<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/projects/README.md"><img src="./assets/built.svg" width="100%" alt="Things I've built"></a>
</p>

<p align="center">
{pairs}
</p>

<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/pages/services.md"><img src="./assets/build.svg" width="100%" alt="What I can build: web apps and sites (ArcheLab, t7sen-url), real-time multiplayer (Coup Online), desktop apps (ResSwap), Discord bots (Leviathan, SystemSeven), game mods (T7UI) and 3D on the web (t7sen.com v2)."></a>
</p>

<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/pages/stack.md"><img src="./assets/stack.svg" width="100%" alt="Tools I ship with: TypeScript, Next.js, React, C#, Tailwind CSS, shadcn/ui, Rust, three.js, GSAP, Motion, JavaScript, Lenis, Radix UI, Python, Tauri 2, Vite, Cloudflare Workers, Durable Objects, Hono, PowerShell, Drizzle ORM, Better Auth, SQLite, Upstash Redis, Vercel, Fastify, HTML, Firebase, Zod, Liveblocks, Vercel AI SDK, discord.js, BepInEx 6, HarmonyX, Il2CppInterop, CSS, Capacitor, ProseMirror, Twitch API, Sentry, PostHog, Resend, Vitest, Playwright, xUnit, ESLint and Prettier."></a>
</p>

<p align="center">
  <a href="https://github.com/T7SEN/T7SEN/blob/main/pages/timeline.md"><img src="./assets/timeline.svg" width="100%" alt="What I've shipped, and when: Leviathan in August 2025, t7sen.com v1 in December 2025, t7sen-url in April 2026, Coup Online in May 2026, SystemSeven in August 2026, ArcheLab in October 2026, then ResSwap, T7UI and t7sen.com v2 in November 2026."></a>
</p>

<p align="center">
  <a href="https://github.com/T7SEN"><img src="./assets/activity.svg" width="100%" alt="Activity over the last 12 months, and the latest public commits."></a>
</p>

<p align="center">
  <a href="https://links.t7sen.com"><img src="./assets/contact.svg" width="100%" alt="Open to full-time roles and freelance work. Every way to reach me is on links.t7sen.com."></a>
</p>
'''
used = [n for n in files if f"./assets/{n}" in readme and n != LIVE_CARD]
ASSETS.mkdir(exist_ok=True)
for n in used:
    (ASSETS / n).write_text(files[n], encoding="utf-8")
(ROOT / "README.md").write_text(readme, encoding="utf-8")
print("wrote README.md and", len(used), "cards in assets/; left", LIVE_CARD, "to the Activity workflow")
