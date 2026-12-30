#!/usr/bin/env python3
"""Draw every illustration used by the profile README and the checkout game.

Run `python3 scripts/generate_assets.py` from anywhere. It needs only the
standard library. Each drawing is written twice, once for each GitHub theme.
Motion uses CSS alone and stops for readers who prefer reduced motion.
"""
from math import cos, pi, sin
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "light": dict(bg="#FAF9FE", bg2="#EFECFB", panel="#FFFFFF", line="#CBC6E3",
                  ink="#17172B", muted="#51526A", violet="#5B3FD6", teal="#0B7A75",
                  coral="#C2413A", amber="#9A5B00", glow="0.20"),
    "dark": dict(bg="#0F1122", bg2="#191634", panel="#1B1D36", line="#454870",
                 ink="#F3F2FC", muted="#B4B6D2", violet="#A594FF", teal="#4FD8C8",
                 coral="#FF8F85", amber="#F5BE5B", glow="0.26"),
}


def text(x, y, words, size, fill, weight=400, anchor="start", font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{words}</text>')


def svg(width, height, title, body, t, css="", radius=22):
    """Wrap a drawing in the shared card: gradient, drifting colour, border."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">
<title>{title}</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<radialGradient id="gv"><stop stop-color="{t['violet']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['violet']}" stop-opacity="0"/></radialGradient>
<radialGradient id="gt"><stop stop-color="{t['teal']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['teal']}" stop-opacity="0"/></radialGradient>
<radialGradient id="gc"><stop stop-color="{t['coral']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['coral']}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath>
</defs>
<style>
.drift-a{{animation:da 18s ease-in-out infinite alternate}}
.drift-b{{animation:db 22s ease-in-out infinite alternate}}
@keyframes da{{to{{transform:translate({width * .10:.0f}px,{height * .12:.0f}px)}}}}
@keyframes db{{to{{transform:translate(-{width * .12:.0f}px,-{height * .10:.0f}px)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#card)">
<rect width="{width}" height="{height}" fill="url(#bg)"/>
<ellipse class="drift-a" cx="{width * .18:.0f}" cy="{height * .1:.0f}" rx="{width * .36:.0f}" ry="{height * .7:.0f}" fill="url(#gv)"/>
<ellipse class="drift-b" cx="{width * .84:.0f}" cy="{height * .92:.0f}" rx="{width * .36:.0f}" ry="{height * .7:.0f}" fill="url(#gt)"/>
<ellipse class="drift-a" cx="{width * .72:.0f}" cy="0" rx="{width * .24:.0f}" ry="{height * .5:.0f}" fill="url(#gc)"/>
{body}
</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="{radius - 1}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
</svg>
'''


def node(x, y, label, colour, t, active=False, w=150, h=58, size=22):
    fill = colour if active else t["panel"]
    ink = (t["panel"] if active else t["ink"])
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" '
            f'fill="{fill}" stroke="{colour}" stroke-width="3"/>'
            + text(x, y + size * .35, label, size, ink, 600, "middle", MONO))


def edge(x1, y1, x2, y2, colour, dashed=False, width=3):
    dash = ' stroke-dasharray="9 9"' if dashed else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" '
            f'stroke-width="{width}" stroke-linecap="round"{dash}/>')


def cross(x, y, colour, r=11, bg="none"):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.7}" fill="{bg}" stroke="{colour}" stroke-width="3"/>'
            f'<path d="M{x - r * .7} {y - r * .7}l{r * 1.4} {r * 1.4}m0 {-r * 1.4}l{-r * 1.4} {r * 1.4}" '
            f'stroke="{colour}" stroke-width="3.5" stroke-linecap="round"/>')


# Hero ----------------------------------------------------------------------

def hero(t):
    a, b, c = (820, 118), (1060, 215), (820, 318)
    css = f'''
.token{{animation:walk 9s ease-in-out infinite}}
@keyframes walk{{
0%,10%{{transform:translate({a[0]}px,{a[1] + 46}px);opacity:0}}
12%{{transform:translate({a[0] + 82}px,{a[1] + 10}px);opacity:1}}
32%,40%{{transform:translate({b[0] - 58}px,{b[1] - 40}px);opacity:1}}
41%,44%{{transform:translate({b[0] - 58}px,{b[1] - 40}px);opacity:0}}
45%{{transform:translate({b[0] - 58}px,{b[1] + 40}px);opacity:1}}
66%,76%{{transform:translate({c[0] + 82}px,{c[1] - 10}px);opacity:1}}
80%,100%{{transform:translate({c[0] + 82}px,{c[1] - 10}px);opacity:0}}}}
.stop{{animation:stop 9s ease-in-out infinite;transform-origin:{a[0]}px 218px}}
@keyframes stop{{0%,78%,100%{{transform:scale(1)}}86%{{transform:scale(1.25)}}}}
'''
    body = (
        text(64, 104, "BIRMINGHAM, UNITED KINGDOM", 19, t["teal"], 700, extra='letter-spacing="3"')
        + text(60, 200, "Ibim Braide", 92, t["ink"], 750, extra='letter-spacing="-2.5"')
        + f'<rect x="64" y="228" width="74" height="7" rx="3.5" fill="{t["violet"]}"/>'
        f'<rect x="146" y="228" width="34" height="7" rx="3.5" fill="{t["teal"]}"/>'
        f'<rect x="188" y="228" width="16" height="7" rx="3.5" fill="{t["coral"]}"/>'
        + text(64, 292, "Software engineer, open-source contributor", 31, t["muted"], 500)
        + text(64, 336, "and developer community organiser", 31, t["muted"], 500)
        + edge(a[0] + 82, a[1] + 10, b[0] - 58, b[1] - 34, t["line"])
        + edge(b[0] - 58, b[1] + 34, c[0] + 82, c[1] - 10, t["line"])
        + edge(a[0], a[1] + 38, c[0], c[1] - 38, t["coral"], True)
        + f'<g class="stop">{cross(a[0], 218, t["coral"], bg=t["panel"])}</g>'
        + node(*a, "idle", t["violet"], t, w=160, h=66, size=25)
        + node(*b, "loading", t["amber"], t, w=180, h=66, size=25)
        + node(*c, "ready", t["teal"], t, w=160, h=66, size=25)
        + f'<circle class="token" r="10" fill="{t["ink"]}" opacity="0"/>'
    )
    return svg(1200, 420, "Ibim Braide: software engineer, open-source contributor and developer community organiser", body, t, css, 26)


# Project plates ------------------------------------------------------------

W, H = 560, 210


def p_state_fence(t):
    css = '''.go{animation:go 6s ease-in-out infinite}.no{animation:no 6s ease-in-out infinite}
@keyframes go{0%,5%{transform:translateX(0)}45%,90%{transform:translateX(290px);opacity:1}100%{transform:translateX(290px);opacity:0}}
@keyframes no{0%,20%{transform:translateX(0)}42%{transform:translateX(118px)}50%{transform:translateX(98px)}80%,100%{transform:translateX(98px);opacity:0}}'''
    posts = "".join(f'<rect x="{x}" y="42" width="12" height="{h}" rx="6" fill="{t["violet"]}"/>'
                    f'<rect x="{x}" y="112" width="12" height="60" rx="6" fill="{t["violet"]}"/>'
                    for x, h in ((262, 26), (286, 26)))
    b = (edge(126, 90, 434, 90, t["line"]) + edge(126, 142, 250, 142, t["line"], True) + posts
         + f'<circle class="go" cx="134" cy="90" r="13" fill="{t["teal"]}"/>'
         f'<circle class="no" cx="134" cy="142" r="13" fill="{t["coral"]}"/>')
    return "A valid transition passes through a fence while an invalid one is turned back", b, css


def p_what_if(t):
    css = '''.bar{animation:grow 5s ease-in-out infinite alternate;transform-origin:150px 0}
.b2{animation-delay:-2.2s}@keyframes grow{from{transform:scaleX(.72)}to{transform:scaleX(1)}}'''
    b = ""
    for i, (y, w1, col, name) in enumerate(((66, 330, t["coral"], "A"), (138, 190, t["teal"], "B"))):
        b += (text(112, y + 14, name, 34, t["ink"], 700, "middle", MONO)
              + f'<rect class="bar b{i + 1}" x="150" y="{y - 18}" width="{w1}" height="40" rx="10" fill="{col}"/>')
    return "Two variants of the same code compared side by side", b, css


def p_visualiser(t):
    css = '''.pulse{animation:pulse 4.5s ease-in-out infinite}.d1{animation-delay:.5s}.d2{animation-delay:1s}
@keyframes pulse{0%,60%,100%{opacity:0}18%,38%{opacity:1}}'''
    pts = {"r": (280, 44), "a": (180, 106), "b": (380, 106), "c": (320, 168), "d": (440, 168), "e": (180, 168)}
    b = "".join(edge(*pts[p], *pts[q], t["line"]) for p, q in ("ra", "rb", "bc", "bd", "ae"))
    for k, (x, y) in pts.items():
        b += f'<rect x="{x - 30}" y="{y - 17}" width="60" height="34" rx="9" fill="{t["panel"]}" stroke="{t["violet"]}" stroke-width="3"/>'
    for i, k in enumerate("bcd"):
        x, y = pts[k]
        b += f'<rect class="pulse d{min(i, 1)}" x="{x - 30}" y="{y - 17}" width="60" height="34" rx="9" fill="{t["amber"]}"/>'
    return "A widget tree in which only one branch rebuilds", b, css


def p_structures(t):
    css = '''.scan{animation:scan 7s steps(1) infinite}
@keyframes scan{0%{transform:translateX(0)}20%{transform:translateX(68px)}40%{transform:translateX(136px)}60%,100%{transform:translateX(204px)}}'''
    vals = (3, 8, 13, 21, 34, 55)
    b = ""
    for i, v in enumerate(vals):
        x = 78 + i * 68
        hit = i == 3
        b += (f'<rect x="{x}" y="62" width="60" height="60" rx="10" fill="{t["teal"] if hit else t["panel"]}" stroke="{t["teal"]}" stroke-width="3"/>'
              + text(x + 30, 101, v, 26, t["panel"] if hit else t["ink"], 650, "middle", MONO))
    b += f'<path class="scan" d="M108 134l13 22h-26z" fill="{t["coral"]}"/>'
    return "A pointer scanning an ordered list until it reaches the value it wants", b, css


def p_textara(t):
    css = '''.mark{animation:mark 7s ease-in-out infinite both;transform-origin:124px 0}.m2{transform-origin:318px 0;animation-delay:.9s}
.thread{stroke-dasharray:240;animation:thread 7s ease-in-out infinite}
@keyframes mark{0%{transform:scaleX(0)}22%,90%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}
@keyframes thread{0%,34%{stroke-dashoffset:240}58%,90%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}'''
    b = ""
    for x in (104, 298):
        b += f'<rect x="{x}" y="34" width="158" height="146" rx="10" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="2"/>'
        b += "".join(f'<rect x="{x + 20}" y="{y}" width="{w}" height="7" rx="3.5" fill="{t["line"]}"/>'
                     for y, w in ((56, 112), (78, 118), (100, 96), (122, 118), (144, 74)))
    b += (f'<rect class="mark" x="124" y="73" width="118" height="17" rx="5" fill="{t["amber"]}" fill-opacity=".75"/>'
          f'<rect class="mark m2" x="318" y="117" width="118" height="17" rx="5" fill="{t["amber"]}" fill-opacity=".75"/>'
          f'<path class="thread" d="M242 82C285 82 276 126 318 126" fill="none" stroke="{t["violet"]}" stroke-width="4" stroke-linecap="round"/>')
    return "Highlights in two separate books joined by a thread", b, css


def p_flashhh(t):
    css = '''.flip{animation:flip 6s ease-in-out infinite;transform-origin:150px 105px}.back{animation:back 6s steps(1) infinite}
@keyframes flip{0%,34%{transform:scaleX(1)}42%{transform:scaleX(.02)}50%,86%{transform:scaleX(1)}93%{transform:scaleX(.02)}100%{transform:scaleX(1)}}
@keyframes back{0%{opacity:0}42%{opacity:1}93%,100%{opacity:0}}'''
    b = (f'<g class="flip"><rect x="80" y="50" width="140" height="110" rx="14" fill="{t["panel"]}" stroke="{t["violet"]}" stroke-width="3"/>'
         + text(150, 123, "?", 50, t["violet"], 700, "middle")
         + f'<g class="back" opacity="0"><rect x="80" y="50" width="140" height="110" rx="14" fill="{t["violet"]}"/>'
         f'<path d="M126 106l17 18 32-36" fill="none" stroke="{t["panel"]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    b += edge(262, 136, 490, 136, t["line"])
    for x, r, c in ((272, 7, "coral"), (300, 9, "amber"), (352, 12, "teal"), (454, 16, "violet")):
        b += f'<circle cx="{x}" cy="136" r="{r}" fill="{t[c]}"/>'
    b += f'<path d="M272 118Q286 100 300 116M300 114Q326 84 352 112M352 110Q403 56 454 108" fill="none" stroke="{t["muted"]}" stroke-width="2.5" stroke-dasharray="4 6"/>'
    return "A flashcard turning over beside review intervals that grow longer", b, css


def p_coleggo(t):
    css = '''.ring{animation:ring 26s linear infinite;transform-origin:280px 105px}@keyframes ring{to{transform:rotate(360deg)}}
.cover{animation:cover 5s ease-in-out infinite}@keyframes cover{0%,30%{opacity:.25}55%,85%{opacity:1}100%{opacity:.25}}'''
    b = f'<circle cx="280" cy="105" r="66" fill="none" stroke="{t["line"]}" stroke-width="3" stroke-dasharray="6 9"/><g class="ring">'
    for i, c in enumerate(("violet", "teal", "amber", "coral")):
        a = i * pi / 2
        x, y = 280 + 66 * cos(a), 105 + 66 * sin(a)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{t[c]}" stroke="{t["bg"]}" stroke-width="4"/>'
    b += '</g>'
    b += (f'<rect x="250" y="84" width="60" height="42" rx="10" fill="{t["panel"]}" stroke="{t["ink"]}" stroke-width="3"/>'
          f'<circle cx="264" cy="128" r="6" fill="{t["ink"]}"/><circle cx="296" cy="128" r="6" fill="{t["ink"]}"/>'
          f'<path d="M258 104h44" stroke="{t["ink"]}" stroke-width="3"/>')
    b += f'<g class="cover"><circle cx="430" cy="105" r="15" fill="none" stroke="{t["teal"]}" stroke-width="3" stroke-dasharray="5 5"/>{edge(362, 105, 404, 105, t["teal"], True)}</g>'
    return "Four commuters sharing a route, with a backup standing by", b, css


def p_verimundi(t):
    css = '''.ping{animation:ping 4.5s ease-out infinite;transform-box:fill-box;transform-origin:center}.q1{animation-delay:1.4s}.q2{animation-delay:2.8s}
@keyframes ping{0%{transform:scale(.4);opacity:.9}70%,100%{transform:scale(2.4);opacity:0}}'''
    b = (f'<circle cx="280" cy="105" r="76" fill="{t["panel"]}" stroke="{t["violet"]}" stroke-width="3"/>'
         f'<g fill="none" stroke="{t["line"]}" stroke-width="2.5"><ellipse cx="280" cy="105" rx="34" ry="76"/>'
         f'<path d="M204 105h152M215 66q65 22 130 0M215 144q65-22 130 0"/></g>')
    for i, (x, y, c) in enumerate(((248, 82, "coral"), (318, 98, "teal"), (276, 146, "amber"))):
        b += f'<circle class="ping q{i}" cx="{x}" cy="{y}" r="13" fill="{t[c]}"/><circle cx="{x}" cy="{y}" r="7" fill="{t[c]}"/>'
    return "A globe with stories surfacing in different regions", b, css


def p_readme(t):
    css = '''.tick{animation:tick 7s ease-in-out infinite both;transform-box:fill-box;transform-origin:center}.t1{animation-delay:.7s}.t2{animation-delay:1.4s}
@keyframes tick{0%{transform:scale(0)}10%,88%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}}'''
    b = (f'<rect x="150" y="28" width="260" height="156" rx="12" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="2"/>'
         f'<rect x="170" y="46" width="220" height="30" rx="7" fill="{t["violet"]}" fill-opacity=".8"/>')
    for i, (y, w) in enumerate(((100, 150), (128, 122), (156, 140))):
        b += (f'<rect x="206" y="{y - 4}" width="{w}" height="8" rx="4" fill="{t["line"]}"/>'
              f'<g class="tick t{i}"><circle cx="182" cy="{y}" r="10" fill="{t["teal"]}"/>'
              f'<path d="M177 {y}l4 4 7-8" fill="none" stroke="{t["panel"]}" stroke-width="2.5" stroke-linecap="round"/></g>')
    return "A document whose statements are checked one by one", b, css


PLATES = {"beautiful-readme": p_readme, "state-fence": p_state_fence, "what-if": p_what_if, "state-visualiser": p_visualiser,
          "data-structures": p_structures, "textara": p_textara, "flashhh": p_flashhh,
          "coleggo": p_coleggo, "verimundi": p_verimundi}


# Communities ---------------------------------------------------------------

def communities(t):
    css = '''.breathe{animation:br 7s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}
.k1{animation-delay:-2s}.k2{animation-delay:-4s}@keyframes br{from{transform:scale(.97)}to{transform:scale(1.03)}}'''
    b = ""
    data = ((380, "violet", "Flutter", "Birmingham"), (600, "teal", "Golang", "Birmingham"), (820, "amber", "Brum.js", "reviving"))
    for i, (x, c, _, _) in enumerate(data):
        dash = ' stroke-dasharray="12 10"' if i == 2 else ""
        b += f'<circle class="breathe k{i}" cx="{x}" cy="150" r="122" fill="{t[c]}" fill-opacity=".14" stroke="{t[c]}" stroke-width="4"{dash}/>'
    for x, c, one, two in data:
        b += text(x, 148, one, 33, t["ink"], 700, "middle") + text(x, 182, two, 23, t[c], 600, "middle")
    return svg(1200, 300, "Three overlapping Birmingham communities: Flutter Birmingham, Golang Birmingham and Brum.js, which is being revived", b, t, css, 26)


# Checkout game -------------------------------------------------------------

POS = {"idle": (160, 150), "submitting": (500, 150), "paid": (850, 72), "failed": (850, 228)}
COL = {"idle": "violet", "submitting": "amber", "paid": "teal", "failed": "coral"}
SCENES = {
    # name: (current state, attempted move or None, was it allowed, caption)
    "idle": ("idle", None, True, "Current state: idle"),
    "submitting": ("submitting", ("idle", "submitting"), True, "Accepted: idle to submitting"),
    "skipped": ("idle", ("idle", "paid"), False, "Rejected: idle to paid"),
    "duplicate": ("submitting", ("submitting", "submitting"), False, "Ignored: duplicate request"),
    "stale": ("submitting", ("submitting", "paid"), False, "Ignored: stale response"),
    "failed": ("failed", ("submitting", "failed"), True, "Accepted: submitting to failed"),
    "paid": ("paid", ("submitting", "paid"), True, "Accepted: submitting to paid"),
    "repeat": ("paid", ("paid", "submitting"), False, "Rejected: paid to submitting"),
}


def scene(name, t):
    current, move, ok, caption = SCENES[name]
    css = '''.halo{animation:halo 3.4s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes halo{0%{transform:scale(1);opacity:.55}80%,100%{transform:scale(1.16,1.5);opacity:0}}
.nudge{animation:nudge 3.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes nudge{0%,100%{transform:scale(1)}50%{transform:scale(1.15)}}'''
    b = ""
    lines = {("idle", "submitting"): (235, 150, 402, 150), ("submitting", "paid"): (598, 132, 772, 86),
             ("submitting", "failed"): (598, 168, 772, 214)}
    for k, xy in lines.items():
        b += edge(*xy, t["teal"] if move == k and ok else t["line"], width=6 if move == k and ok else 3)
    red = t["coral"]
    if not ok:
        if name == "skipped":
            b += f'<path d="M160 118C180 30 560 14 772 60" fill="none" stroke="{red}" stroke-width="4" stroke-dasharray="10 10"/><g class="nudge">{cross(440, 37, red, bg=t["panel"])}</g>'
        elif name == "duplicate":
            b += f'<path d="M455 118C440 40 560 40 545 118" fill="none" stroke="{red}" stroke-width="4" stroke-dasharray="10 10"/><g class="nudge">{cross(500, 60, red, bg=t["panel"])}</g>'
        else:
            b += f'<path d="M598 132L772 86" stroke="{red}" stroke-width="4" stroke-dasharray="10 10"/><g class="nudge">{cross(685, 109, red, bg=t["panel"])}</g>'
    x, y = POS[current]
    b += f'<rect class="halo" x="{x - 95}" y="{y - 34}" width="190" height="68" rx="34" fill="{t[COL[current]]}"/>'
    for k, (x, y) in POS.items():
        b += node(x, y, k, t[COL[k]], t, k == current, w=190 if k == "submitting" else 152, h=66, size=25)
    b += text(40, 272, caption, 25, t["ink"] if ok else red, 650)
    return svg(1000, 300, f"Checkout state machine. {caption}. The checkout is now {current}.", b, t, css, 24)


def main():
    OUT.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        files = {"hero": hero(t), "communities": communities(t)}
        for name, draw in PLATES.items():
            title, body, css = draw(t)
            width = W
            if name == "state-fence":  # the lead project spans the whole page
                width, body = 1000, f'<g transform="translate({(1000 - W) // 2} 0)">{body}</g>'
            files[f"project-{name}"] = svg(width, H, title, body, t, css)
        for name in SCENES:
            files[f"checkout-{name}"] = scene(name, t)
        for name, content in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
    print(f"Wrote {len(list(OUT.glob('*.svg')))} files to {OUT}")


if __name__ == "__main__":
    main()
