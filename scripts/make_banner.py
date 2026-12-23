"""Draws the animated README banner: python3 scripts/make_banner.py

One script makes all four files (wide/mobile, dark/light) in assets/.
Without animation, every element sits in its finished state.
"""
from pathlib import Path

LOOP = 13  # seconds
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", line="#30363d", text="#e6edf3", dim="#8b949e",
                 blue="#58a6ff", purple="#bc8cff", green="#3fb950", orange="#f0883e"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", line="#d0d7de", text="#1f2328", dim="#59636e",
                  blue="#0969da", purple="#8250df", green="#1a7f37", orange="#bc4c00"),
}
LAYOUTS = {
    "wide": dict(
        w=840, h=390, fs=20, char=12, x=32, prompt_y=82,
        ask='ask "who funds rural schools in India?"',
        nodes=dict(sup=(32, 190, 176, 56, "supervisor"),
                   r1=(332, 124, 196, 50, "researcher"), r2=(332, 193, 196, 50, "researcher"),
                   r3=(332, 262, 196, 50, "researcher"), ans=(652, 190, 156, 56, "answer")),
        out=["M208 218 C270 218 270 149 332 149", "M208 218 H332", "M208 218 C270 218 270 287 332 287"],
        back=["M528 149 C590 149 590 218 652 218", "M528 218 H652", "M528 287 C590 287 590 218 652 218"],
        done_y=354, done="answer ready, every claim cited", cite_inline=True),
    "mobile": dict(
        w=420, h=452, fs=18, char=10.8, x=22, prompt_y=80,
        ask='ask "who funds schools?"',
        nodes=dict(sup=(125, 112, 170, 50, "supervisor"),
                   r1=(18, 214, 120, 50, "agent"), r2=(150, 214, 120, 50, "agent"),
                   r3=(282, 214, 120, 50, "agent"), ans=(125, 316, 170, 50, "answer")),
        out=["M210 162 C210 190 78 186 78 214", "M210 162 V214", "M210 162 C210 190 342 186 342 214"],
        back=["M78 264 C78 292 210 288 210 316", "M210 264 V316", "M342 264 C342 292 210 288 210 316"],
        done_y=416, done="every claim cited", cite_inline=True),
}


def build(layout, c):
    L, css, out = layout, [], []
    fs, ch, n = L["fs"], L["char"], 0

    def anim(frames, timing="ease-out"):
        nonlocal n
        n += 1
        css.append(f"@keyframes k{n}{{{frames}}}.a{n}{{animation:k{n} {LOOP}s {timing} infinite}}")
        return f"a{n}"

    def appear(at, dur=2.5):
        return anim(f"0%,{at}%{{opacity:0}}{at+dur}%,96%{{opacity:1}}100%{{opacity:0}}")

    def text(x, y, s, fill, size=fs, extra=""):
        width = len(s) * ch * size / fs
        return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" textLength="{width:g}" '
                f'lengthAdjust="spacingAndGlyphs" {extra}>{s}</text>')

    # window
    out.append(f'<rect x="1" y="1" width="{L["w"]-2}" height="{L["h"]-2}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>')
    out.append(f'<path d="M1 40V13a12 12 0 0 1 12-12H{L["w"]-13}a12 12 0 0 1 12 12V40Z" fill="{c["bar"]}" stroke="{c["line"]}"/>')
    for i, col in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        out.append(f'<circle cx="{22+i*20}" cy="21" r="6" fill="{col}"/>')

    # typed question: a cover shrinks to the right while the caret follows its edge
    x, y = L["x"], L["prompt_y"]
    tx, tw = x + 2 * ch, len(L["ask"]) * ch
    out.append(text(x, y, "$", c["green"]))
    typed = anim("0%{opacity:1}96%{opacity:1}100%{opacity:0}")
    out.append(f'<g class="{typed}">' + text(tx, y, L["ask"], c["text"]) + "</g>")
    steps = f"steps({len(L['ask'])},end)"
    cover = anim(f"0%,3%{{transform:scaleX(1);animation-timing-function:{steps}}}19%,100%{{transform:scaleX(0)}}", "linear")
    out.append(f'<rect class="{cover}" x="{tx:g}" y="{y-fs}" width="{tw+2:g}" height="{fs*1.4:g}" fill="{c["bg"]}" '
               f'style="transform-origin:{tx+tw+2:g}px 0;transform:scaleX(0)"/>')
    caret = anim(f"0%,3%{{transform:translateX({-tw:g}px);animation-timing-function:{steps}}}19%,99.9%{{transform:translateX(0)}}100%{{transform:translateX({-tw:g}px)}}", "linear")
    out.append(f'<rect class="{caret}" x="{tx+tw+3:g}" y="{y-fs*.82:g}" width="{ch*.8:g}" height="{fs:g}" fill="{c["blue"]}"/>')

    # wires, then a light travelling along each
    def wires(paths, color, at):
        for i, d in enumerate(paths):
            s = at + i * 1.5
            out.append(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="2"/>')
            out.append(f'<path class="{appear(s+5)}" d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-opacity=".55"/>')
            p = anim(f"0%,{s}%{{stroke-dashoffset:14;opacity:0}}{s+.5}%{{opacity:1}}{s+8}%{{stroke-dashoffset:-100;opacity:1}}{s+8.5}%,100%{{stroke-dashoffset:-100;opacity:0}}", "linear")
            out.append(f'<path class="{p}" d="{d}" pathLength="100" fill="none" stroke="{color}" stroke-width="5" '
                       f'stroke-linecap="round" stroke-dasharray="12 200" opacity="0"/>')
    wires(L["out"], c["purple"], 24)
    wires(L["back"], c["blue"], 53)

    def node(key, color, at, cite=None):
        nx, ny, w, h, label = L["nodes"][key]
        size = fs - 2
        lw = (len(label) + (4 if cite else 0)) * ch * size / fs
        lx, ly = nx + (w - lw) / 2, ny + h / 2 + size * .34
        box = f'x="{nx}" y="{ny}" width="{w}" height="{h}" rx="10"'
        out.append(f'<rect {box} fill="{c["bar"]}" stroke="{c["line"]}" stroke-width="2"/>')
        out.append(text(lx, ly, label, c["dim"], size))
        out.append(f'<g class="{appear(at)}"><rect {box} fill="{c["bar"]}" stroke="{color}" stroke-width="2"/>'
                   + text(lx, ly, label, c["text"], size) + "</g>")
        if cite:
            bar = anim(f"0%,{at+1}%{{transform:scaleX(0);opacity:1}}{cite[1]}%{{transform:scaleX(1);opacity:1}}{cite[1]+3}%,100%{{transform:scaleX(1);opacity:0}}", "linear")
            out.append(f'<rect class="{bar}" x="{nx+12}" y="{ny+h-9}" width="{w-24}" height="3" rx="1.5" fill="{color}" '
                       f'opacity="0" style="transform-origin:{nx+12}px 0"/>')
            out.append(f'<g class="{appear(cite[1])}">' + text(lx + (len(label)+1)*ch*size/fs, ly, f"[{cite[0]}]", c["orange"], size, 'font-weight="700"') + "</g>")
    node("sup", c["purple"], 20)
    for i in range(3):
        node(f"r{i+1}", c["blue"], 32 + i * 1.5, (i + 1, 46 + i * 3))
    node("ans", c["green"], 63)

    # result
    y = L["done_y"]
    out.append(f'<g class="{appear(68)}">' + text(x, y, "✓", c["green"], extra='font-weight="700"')
               + text(tx, y, L["done"], c["text"]) + "</g>")
    for i in range(3):
        out.append(f'<g class="{appear(71+i*2)}">' + text(tx + (len(L["done"]) + 1 + i * 4) * ch, y, f"[{i+1}]", c["orange"], extra='font-weight="700"') + "</g>")

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L["w"]} {L["h"]}" width="{L["w"]}" height="{L["h"]}" '
            f'role="img" aria-labelledby="t" font-family="{FONT}"><title id="t">A question goes to a supervisor agent, '
            f'fans out to three researchers, and returns as a cited answer</title><style>{"".join(css)}'
            f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>\n' + "\n".join(out) + "\n</svg>\n")


root = Path(__file__).resolve().parent.parent / "assets"
root.mkdir(exist_ok=True)
for lname, layout in LAYOUTS.items():
    for tname, theme in THEMES.items():
        (root / f"banner-{lname}-{tname}.svg").write_text(build(layout, theme))
