"""Draws the README's animated SVGs: python3 assets/build.py path/to/Inter-variable.woff2

Text is converted to outlines, because GitHub shows SVGs as images and those cannot load fonts.
Needs fonttools and brotli.
"""
import re
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

BONE, INK, ORANGE, STONE = "#e4e2dd", "#0e0e0c", "#ff4a1c", "#5f5c57"
OUT = Path(__file__).parent
FONTS = {w: instantiateVariableFont(TTFont(sys.argv[1]), {"wght": w, "opsz": 32}) for w in (500, 650)}


def text(words, x, y, size, weight=500, fill=INK, anchor="start", tracking=-0.02):
    font = FONTS[weight]
    glyphs, names, unit = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    chars = [names[ord(c)] for c in words]
    width = sum(glyphs[c].width * unit + tracking * size for c in chars) - tracking * size
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
    for c in chars:
        glyphs[c].draw(TransformPen(pen, (unit, 0, 0, -unit, x, y)))
        x += glyphs[c].width * unit + tracking * size
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def box(x, y, w, h, fill, stroke=INK, moves=""):
    return f'<rect {moves} x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h / 2, 24)}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'


def wire(d, delay, cycle):
    return (f'<path d="{d}" fill="none" stroke="#b5b1a9" stroke-width="3"/>'
            f'<path class="pulse" pathLength="100" d="{d}" style="animation-duration:{cycle}s;animation-delay:{delay}s"/>')


def timed(name, cycle, delay):
    return f'class="{name}" style="animation-duration:{cycle}s;animation-delay:{delay}s"'


def save(name, width, height, title, body, css=""):
    style = f"""
.pulse{{fill:none;stroke:{ORANGE};stroke-width:7;stroke-linecap:round;stroke-dasharray:7 200;stroke-dashoffset:8;animation:run linear infinite}}
@keyframes run{{0%{{stroke-dashoffset:8}}45%,100%{{stroke-dashoffset:-101}}}}
.lit{{animation:lit ease-in-out infinite}}
@keyframes lit{{0%,4%,46%,100%{{stroke:{INK};stroke-width:3px}}12%,34%{{stroke:{ORANGE};stroke-width:7px}}}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop ease-out infinite}}
@keyframes pop{{0%,41%,62%,100%{{transform:scale(1)}}47%{{transform:scale(1.09)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.pulse{{display:none}}}}"""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{title}</title>'
           f'<style>{style}</style><rect width="{width}" height="{height}" rx="28" fill="{BONE}"/>{body}</svg>')
    (OUT / name).write_text(re.sub(r"\n+", "\n", svg))
    print(name, len(svg) // 1024, "KB")


# Each stroke of "Kumar" in writing order, with its share of the writing time. Same artwork as the portfolio.
STROKES = [
    ("M92 50 C84 130 70 215 50 300", 1),
    ("M214 54 C172 118 122 160 78 184 C124 190 156 300 204 300 C232 300 250 284 262 258", 2),
    ("M280 180 C266 226 250 300 290 300 C330 300 356 240 372 180 C360 226 348 300 382 300 C402 300 414 286 424 266", 1.8),
    ("M450 180 C444 220 434 262 424 300 C438 240 466 180 496 180 C524 180 512 240 500 300 C514 240 542 180 572 180 C600 180 588 232 580 264 C574 290 584 300 600 300 C620 300 632 284 642 262", 2.6),
    ("M762 178 C708 150 646 196 644 254 C642 312 702 312 732 262 C746 238 756 208 764 180 C750 226 738 300 776 300 C804 300 822 282 834 258", 2.2),
    ("M856 180 C850 222 840 262 830 300 C844 240 870 186 922 186", 1.2),
]


def hero():
    parts = [text("Naveen", 46, 152, 124, 650, tracking=-0.062)]
    parts.append(f'<g transform="translate(442 42) scale(.365) translate(56 0) skewX(-11)" fill="none" stroke="{ORANGE}" stroke-width="35" stroke-linecap="round" stroke-linejoin="round">')
    at = 0.3
    for d, pace in STROKES:
        seconds = pace * 0.2
        parts.append(f'<path class="ink" pathLength="100" d="{d}" style="animation-duration:{seconds:.2f}s;animation-delay:{at:.2f}s"/>')
        at += seconds
    parts.append("</g>")
    parts.append(text("AI and full-stack engineer. AI intern at Nosana.", 50, 212, 29, fill=STONE))

    # The portfolio's robot face.
    parts.append(f'<rect x="858" y="66" width="98" height="58" rx="24" fill="none" stroke="{INK}" stroke-width="7"/>'
                 f'<g class="look"><g class="blink"><rect x="886" y="82" width="9" height="18" rx="4.5" fill="{INK}"/>'
                 f'<rect x="919" y="82" width="9" height="18" rx="4.5" fill="{INK}"/></g>'
                 f'<path d="M898 106q9 7 18 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')

    lanes = [
        ("Discord question", "Nosa", "AI support agent", "Answer"),
        ("Any UPI QR", "SolUPI", "Solana payments, devnet", "Receipt"),
        ("Loan application", "Credit Risk Engine", "ML models and agents", "Reasons"),
    ]
    for i, (source, name, note, result) in enumerate(lanes):
        y, delay = 262 + i * 116, 2 + i * 1.5
        mid = y + 46
        parts.append(wire(f"M290 {mid}H800", delay, 4.5))
        parts.append(box(40, y + 14, 256, 64, BONE) + text(source, 168, mid + 9, 27, anchor="middle"))
        parts.append(box(350, y, 378, 92, INK, moves=timed("lit", 4.5, delay)) + text(name, 539, y + 42, 32, 650, BONE, "middle") + text(note, 539, y + 73, 24, fill="#b9b5ad", anchor="middle"))
        parts.append(f'<g {timed("pop", 4.5, delay)}>' + box(792, y + 14, 168, 64, ORANGE) + text(result, 876, mid + 10, 28, 650, anchor="middle") + "</g>")
    save("hero.svg", 1000, 622, "Naveen Kumar: what I build", "".join(parts), """
.ink{stroke-dasharray:100 200;animation:write ease-in-out backwards}
@keyframes write{from{stroke-dashoffset:101;opacity:0}1%{opacity:1}to{stroke-dashoffset:0;opacity:1}}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 4.5s infinite}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
.look{animation:look 9s ease-in-out infinite}
@keyframes look{0%,20%,80%,100%{transform:translate(0,0)}30%,45%{transform:translate(-9px,3px)}55%,70%{transform:translate(8px,2px)}}""")


def solupi():
    parts = []
    steps = [("Scan", "the shop's QR"), ("Check", "price and safety"), ("Sign", "in your wallet"), ("Verify", "on-chain")]
    parts.append(wire("M130 110H870", 0.5, 5))
    for i, (name, note) in enumerate(steps):
        x = 24 + i * 251
        last = i == len(steps) - 1
        moves = timed("pop", 5, 0.5) if last else timed("lit", 5, i * 0.75)
        parts.append(f"<g {moves if last else ''}>" + box(x, 50, 199, 120, ORANGE if last else INK, moves="" if last else moves))
        parts.append(text(name, x + 99.5, 104, 36, 650, INK if last else BONE, "middle"))
        parts.append(text(note, x + 99.5, 142, 23, fill=INK if last else "#b9b5ad", anchor="middle") + "</g>")
    save("solupi-flow.svg", 1000, 220, "How a SolUPI payment works", "".join(parts))


hero()
solupi()
