"""Draws every animation on the profile. Run: python tools/make_assets.py (needs fonttools and brotli)."""
import base64
import calendar
import io
import json
import math
import pathlib
import random

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {
    "dark": dict(ink="#f0f6fc", dim="#9198a1", line="#3d444d", key="#b39dfa", bad="#ff7b72", ok="#56d394", on="#0d1117"),
    "light": dict(ink="#1f2328", dim="#59636e", line="#c5ccd3", key="#6a45c9", bad="#c62f3b", ok="#1a7f4b", on="#ffffff"),
}
EM = 0.7  # advance width of Martian Mono, checked in main()


def face(weight, text):
    font = TTFont(ROOT / "fonts" / f"martian-mono-latin-{weight}-normal.woff2")
    opts = subset.Options(flavor="woff2", layout_features=[], desubroutinize=True)
    sub = subset.Subsetter(opts)
    sub.populate(text=text)
    sub.subset(font)
    font.flavor = "woff2"
    buf = io.BytesIO()
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f'@font-face{{font-family:M;font-weight:{weight};src:url(data:font/woff2;base64,{data})}}'


def svg(w, h, title, css, body, c):
    text = "".join(sorted({ch for ch in body + title if 32 <= ord(ch) < 127}))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title><style>{face(400, text)}{face(800, text)}'
            f'text{{font-family:M,ui-monospace,Menlo,Consolas,monospace;font-size:13px;fill:{c["dim"]}}}'
            f'.b{{font-weight:800}}.i{{fill:{c["ink"]}}}.k{{fill:{c["key"]}}}.r{{fill:{c["bad"]}}}.g{{fill:{c["ok"]}}}'
            f'{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.move{{display:none}}.still{{display:inline!important}}}}'
            f'</style>{body}</svg>')


# ---------------------------------------------------------------- header

LINES = [
    "Dereferencing null since 0x00.",
    "Detecting threats in encrypted traffic.",
    "My homelab has better uptime than my sleep.",
    "Proving access rules before they ship.",
    "Containing ransomware in Kubernetes.",
    "Currently watching: packets and donghua.",
]


def header(c, w):
    """The handle is a pointer. It visits each address and prints the string stored there."""
    small = w < 600
    h = 214 if small else 282
    name, size = (52, 14.2) if small else (92, 22)
    top = 98 if small else 146
    ch = 44 if small else 62
    cw = w / len(LINES)
    cells, addr = [], 0
    for i, s in enumerate(LINES):
        x = i * cw
        raw = " ".join(f"{ord(k):02x}" for k in s[: 2 if small else 4])
        cells.append(f'<rect x="{x + .5:.1f}" y="{top}.5" width="{cw - (1 if i == 5 else 0):.1f}" height="{ch}" fill="none" stroke="{c["line"]}"/>'
                     f'<text x="{x + cw / 2:.1f}" y="{top + ch * .42:.0f}" text-anchor="middle" style="font-size:{10 if small else 12}px">0x{addr:02x}</text>'
                     f'<text class="i" x="{x + cw / 2:.1f}" y="{top + ch * .8:.0f}" text-anchor="middle" style="font-size:{11 if small else 14}px">{raw}</text>')
        addr += len(s) + 1  # each string ends with a null byte
    step, hold, hop = 0.045, 2.3, 0.55
    spans = [hop + len(s) * step + hold for s in LINES]
    total = sum(spans)
    # pointer: rests on a cell, then slides to the next one
    kt, vals, t = [0.0], ["0 0"], 0.0
    for i, d in enumerate(spans):
        t += d
        here, nxt = i * cw, ((i + 1) % 6) * cw
        kt += [(t - .001) / total, min((t + hop * .8) / total, 1.0)] if i < 5 else [1 - hop * .8 / total, 1.0]
        vals += [f"{here:.1f} 0", f"{nxt:.1f} 0"]
    spl = ";".join(["0.6 0 0.2 1"] * (len(kt) - 1))
    slide = (f'<animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
             f'keyTimes="{";".join(f"{k:.5f}" for k in kt)}" calcMode="spline" keySplines="{spl}" dur="{total:.2f}s" repeatCount="indefinite"/>')
    y = h - (18 if small else 22)
    defs, rows, t = [], [], 0.0
    adv = size * EM
    for i, s in enumerate(LINES):
        n = len(s)
        fr = ([(0.0, 0)] if i else []) + [(t if i else 0.0, 0)] + [(t + hop + k * step, k) for k in range(1, n + 1)] + [(t + spans[i] - .05, 0)]
        kts = ";".join(f"{a / total:.5f}" for a, _ in fr)
        a = f'keyTimes="{kts}" dur="{total:.2f}s" calcMode="discrete" repeatCount="indefinite"'
        defs.append(f'<clipPath id="l{i}"><rect x="0" y="{y - size * 1.2:.0f}" width="0" height="{size * 1.7:.0f}">'
                    f'<animate attributeName="width" values="{";".join(f"{k * adv:.1f}" for _, k in fr)}" {a}/></rect></clipPath>')
        rows.append(f'<text class="i" clip-path="url(#l{i})" x="0" y="{y}" style="font-size:{size}px">{s}</text>')
        t += spans[i]
    label = "nullpointerx0"
    lw = len(label) * (11 if small else 15) * EM
    # the label stays inside the picture at both ends while the arrow tracks the cell
    first, last = max(lw / 2, cw / 2), min(w - lw / 2, w - cw / 2)
    lvals = []
    for v in vals:
        cx = float(v.split()[0]) + cw / 2
        lvals.append(f"{min(max(cx, first), last):.1f} 0")
    lab = (f'<animateTransform attributeName="transform" type="translate" values="{";".join(lvals)}" '
           f'keyTimes="{";".join(f"{k:.5f}" for k in kt)}" calcMode="spline" keySplines="{spl}" dur="{total:.2f}s" repeatCount="indefinite"/>')
    ly = top - (17 if small else 24)

    def pointer(anim, lanim, tx, lx):
        return (f'<g transform="translate({tx:.1f} 0)">{anim}<rect x="0" y="{top}" width="{cw:.1f}" height="{ch + 1}" fill="{c["key"]}" fill-opacity=".2"/>'
                f'<rect x="1" y="{top + 1}" width="{cw - 2:.1f}" height="{ch - 1}" fill="none" stroke="{c["key"]}" stroke-width="2"/>'
                f'<path d="M{cw / 2 - 7:.1f} {top - 11}h14l-7 9z" fill="{c["key"]}"/></g>'
                f'<g transform="translate({lx:.1f} 0)">{lanim}<text class="b k" y="{ly}" text-anchor="middle" style="font-size:{11 if small else 15}px">{label}</text></g>')

    body = (f'<defs>{"".join(defs)}</defs><text class="b i" x="{-name * .05:.1f}" y="{name * .82:.0f}" style="font-size:{name}px;letter-spacing:-.045em">Pranav V</text>'
            f'{"".join(cells)}<g class="move">{pointer(slide, lab, 0, first)}{"".join(rows)}</g>'
            f'<g class="still" style="display:none">{pointer("", "", cw, min(max(1.5 * cw, first), last))}<text class="i" x="0" y="{y}" style="font-size:{size}px">{LINES[1]}</text></g>')
    return svg(w, h, "Pranav V. The handle nullpointerx0 is a pointer that visits six addresses and prints the string at each one: " + " ".join(LINES), "", body, c)


# ---------------------------------------------------------------- AnchorGate

def anchorgate(c, w):
    """Three programs send traffic. Only the shape of the packets decides the colour after the gate."""
    small = w < 600
    lane_h, top = (74, 34) if small else (82, 40)
    h = top + 3 * lane_h + 4
    gate = round(w * .5)
    period = 560
    rnd = random.Random(7)

    def agent():
        bars, x = [], 6
        while x < period - 60:
            for _ in range(rnd.randint(2, 7)):
                bars.append((x, rnd.randint(5, 21), rnd.randint(6, 21)))
                x += rnd.randint(6, 13)
            x += rnd.randint(34, 96)
        return bars

    beacon = [(x, 15, 18) for x in range(20, period, 56)]  # same size, same gap, every time
    lanes = [("opencode", agent(), "ok", "benign"), ("malware emulator", beacon, "bad", "command channel"), ("codex", agent(), "ok", "benign")]
    body = [f'<defs><clipPath id="a"><rect width="{gate}" height="{h}"/></clipPath><clipPath id="z"><rect x="{gate}" width="{w - gate}" height="{h}"/></clipPath></defs>']
    for i, (who, bars, col, verdict) in enumerate(lanes):
        y = top + i * lane_h + 46
        d = "".join(f"M{x + k * period} {y}v{-u}M{x + k * period} {y}v{dn}" for k in range(-1, 2) for x, u, dn in bars)
        for clip, colour, sw in (("a", c["dim"], 2.5), ("z", c[col], 3.5)):
            body.append(f'<g clip-path="url(#{clip})"><path class="s" d="{d}" stroke="{colour}" stroke-width="{sw}" fill="none"/></g>')
        body.append(f'<path d="M0 {y}H{w}" stroke="{c["line"]}"/>'
                    f'<text x="0" y="{y - 29}" style="font-size:{11 if small else 13}px">{who}</text>'
                    f'<text class="b {"r" if col == "bad" else "g"}" x="{w}" y="{y - 29}" text-anchor="end" style="font-size:{12 if small else 15}px">{verdict}</text>')
    note = "sizes, directions, timing" if small else "it sees sizes, directions and timing, never the content"
    body.append(f'<path d="M{gate} {top - 14}V{h}" stroke="{c["key"]}" stroke-width="3"/><path class="p" d="M{gate} {top - 14}V{h}" stroke="{c["key"]}" stroke-width="13" stroke-opacity=".25"/>'
                f'<text class="k" x="{gate}" y="14" text-anchor="middle" style="font-size:{11 if small else 13}px">{note}</text>')
    css = (f'.s{{animation:s 15s linear infinite}}@keyframes s{{to{{transform:translateX({period}px)}}}}'
           '.p{animation:p 2.2s ease-in-out infinite}@keyframes p{50%{stroke-opacity:.06}}')
    return svg(w, h, "Traffic from three programs passes a gate. Two come out benign. The malware emulator, whose packets repeat at a fixed interval, is flagged as a command channel.", css, "".join(body), c)


# ---------------------------------------------------------------- ADCE

def adce(c, w):
    """The project's own demo: one query, 57 rows for a loan service and none for marketing."""
    small = w < 600
    h, gap = (142, 5) if small else (166, 7)
    bw = (w - 18 * gap) / 19
    bh, top = (16, 78) if small else (20, 88)
    big, mid = (30, 11) if small else (44, 15)
    body = []
    for i in range(57):
        x, y = (i % 19) * (bw + gap), top + (i // 19) * (bh + gap)
        dl = (i % 19) * .035 + (i // 19) * .05
        body.append(f'<rect x="{x + .75:.1f}" y="{y + .75:.1f}" width="{bw - 1.5:.1f}" height="{bh - 1.5:.1f}" rx="2" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>'
                    f'<rect class="q" x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{bh}" rx="2" fill="{c["ok"]}" style="animation-delay:{dl:.2f}s"/>')
    for cls, purpose, n, col in (("on", "LOAN_ASSESSMENT", "57 rows", "g"), ("off", "CROSS_SELL", "0 rows", "r")):
        body.append(f'<g class="{cls}"><text x="0" y="{big * .78 + 8:.0f}" style="font-size:{mid}px">purpose <tspan class="i b">{purpose}</tspan></text>'
                    f'<text class="b {col}" x="{w}" y="{big * .8 + 6:.0f}" text-anchor="end" style="font-size:{big}px;letter-spacing:-.04em">{n}</text></g>')
    css = ('.q{animation:q 9s infinite both}@keyframes q{0%,46%{opacity:1}52%,95%{opacity:0}100%{opacity:1}}'
           '.on{animation:on 9s infinite}@keyframes on{0%,45%{opacity:1}48%,97%{opacity:0}100%{opacity:1}}'
           '.off{opacity:0;animation:off 9s infinite}@keyframes off{0%,47%{opacity:0}50%,95%{opacity:1}98%,100%{opacity:0}}')
    return svg(w, h, "The same query returns 57 rows when the purpose is LOAN_ASSESSMENT and 0 rows when it is CROSS_SELL.", css, "".join(body), c)


# ---------------------------------------------------------------- KubeHeal

STEPS = ["freeze", "snapshot", "quarantine", "restore", "rescan", "release"]


def kubeheal(c, w):
    """One pod starts encrypting files. The Executor walks it through six steps."""
    small = w < 600
    n = 7 if small else 11
    size = 42 if small else 52
    gap = (w - n * size) / (n - 1)
    top = 12
    sick = n // 2
    h = 154 if small else 142
    body = []

    def files(x, y, col, cls=""):
        k = size / 52
        return "".join(f'<rect class="{cls}" x="{x + 11 * k:.1f}" y="{y + (13 + j * 10) * k:.1f}" width="{ln * k:.1f}" height="{4.5 * k:.1f}" fill="{col}"/>' for j, ln in enumerate((30, 21, 26)))

    for i in range(n):
        x = i * (size + gap)
        body.append(f'<rect x="{x + 1:.1f}" y="{top}" width="{size - 2}" height="{size}" rx="9" fill="none" stroke="{c["ok"]}" stroke-width="2" class="{'heal' if i == sick else 'pod'}"/>'
                    + files(x, top, c["ok"], "heal" if i == sick else ""))
    x = sick * (size + gap)
    rnd = random.Random(3)
    k = size / 52
    noise = "".join(f'<rect x="{x + (11 + a * 6) * k:.1f}" y="{top + (12 + b * 6) * k:.1f}" width="{4.5 * k:.1f}" height="{4.5 * k:.1f}" fill="{c["bad"]}"/>'
                    for a in range(5) for b in range(5) if rnd.random() < .62)
    body.append(f'<g class="ill"><rect x="{x + 1:.1f}" y="{top}" width="{size - 2}" height="{size}" rx="9" fill="none" stroke="{c["bad"]}" stroke-width="2.5"/>{noise}</g>'
                f'<rect class="ring" x="{x - 6:.1f}" y="{top - 7}" width="{size + 12}" height="{size + 14}" rx="14" fill="none" stroke="{c["key"]}" stroke-width="3" pathLength="100" stroke-dasharray="100"/>')
    dur = 15.0
    css = ['.ill{opacity:0;animation:ill 15s infinite}@keyframes ill{0%,9%{opacity:0}11%,56%{opacity:1}60%,100%{opacity:0}}',
           '.heal{animation:heal 15s infinite}@keyframes heal{0%,9%{opacity:1}11%,56%{opacity:0}61%,100%{opacity:1}}',
           '.ring{stroke-dashoffset:100;opacity:0;animation:ring 15s infinite}@keyframes ring{0%,40%{stroke-dashoffset:100;opacity:0}41%{opacity:1}50%,82%{stroke-dashoffset:0;opacity:1}88%,100%{stroke-dashoffset:0;opacity:0}}']
    fs = 11 if small else 14
    cols = 3 if small else 6
    cw = w / cols
    y0 = top + size + (32 if small else 40)
    for i, s in enumerate(STEPS):
        px, py = (i % cols) * cw, y0 + (i // cols) * 36
        a = 16 + i * 12
        body.append(f'<path d="M{px:.1f} {py}h{cw - 10:.1f}" stroke="{c["line"]}" stroke-width="3"/>'
                    f'<path class="t{i}" d="M{px:.1f} {py}h{cw - 10:.1f}" stroke="{c["key"]}" stroke-width="3" pathLength="100" stroke-dasharray="100"/>'
                    f'<text x="{px:.1f}" y="{py + 19}" style="font-size:{fs}px">{s}</text><text class="b i w{i}" x="{px:.1f}" y="{py + 19}" style="font-size:{fs}px">{s}</text>')
        css.append(f'.t{i}{{animation:t{i} {dur}s infinite}}@keyframes t{i}{{0%,{a}%{{stroke-dashoffset:100}}{a + 11}%,97%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}'
                   f'.w{i}{{opacity:0;animation:w{i} {dur}s infinite}}@keyframes w{i}{{0%,{a - 1}%{{opacity:0}}{a + 1}%,{a + 11}%{{opacity:1}}{min(a + 13, 100)}%,100%{{opacity:0}}}}')
    return svg(w, h, "One pod in a row starts encrypting files and turns red. It is frozen, snapshotted, quarantined, restored, rescanned and released healthy.", "".join(css), "".join(body), c)


# ---------------------------------------------------------------- SEATL

# Real output of `seatl_cli_xl 5 5`: vertex labels and the weight of every edge, a = 22.
M, N = [1, 3, 5, 8, 9], [2, 4, 6, 7, 10]
WEIGHT = [[38, 39, 26, 25, 32], [29, 34, 22, 43, 35], [36, 23, 31, 28, 27], [41, 30, 46, 40, 33], [37, 24, 45, 44, 42]]


def seatl(c, w):
    """Edges appear in order of weight. Every weight from 22 to 46 turns up exactly once."""
    small = w < 600
    gw = w if small else 440
    h = 356 if small else 232
    top, bot, r = 24, (176 if small else 206), (15 if small else 19)
    xs = [r + 2 + i * (gw - 2 * r - 4) / 4 for i in range(5)]
    order = sorted((WEIGHT[i][j], i, j) for i in range(5) for j in range(5))
    body = "".join(f'<path d="M{xs[i]:.1f} {top}L{xs[j]:.1f} {bot}" stroke="{c["line"]}" stroke-opacity=".55"/>' for _, i, j in order)
    ox, oy = (0, 208) if small else (gw + 70, 5)
    cw, ch, g = ((w - 24) / 5, 24, 6) if small else ((w - ox - 32) / 5, 38, 8)
    slots = ""
    for k, (wt, i, j) in enumerate(order):
        d = f"animation-delay:{k * .26:.2f}s"
        body += f'<path class="e" d="M{xs[i]:.1f} {top}L{xs[j]:.1f} {bot}" stroke="{c["key"]}" stroke-width="2.5" pathLength="100" stroke-dasharray="100" style="{d}"/>'
        x, y = ox + (k % 5) * (cw + g), oy + (k // 5) * (ch + g)
        slots += (f'<rect x="{x + .5:.1f}" y="{y + .5}" width="{cw - 1:.1f}" height="{ch - 1}" rx="3" fill="none" stroke="{c["line"]}"/>'
                  f'<g class="f" style="{d}"><rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="3" fill="{c["key"]}"/>'
                  f'<text class="b" x="{x + cw / 2:.1f}" y="{y + ch / 2 + 5}" text-anchor="middle" style="fill:{c["on"]};font-size:{12 if small else 14}px">{wt}</text></g>')
    for labels, y in ((M, top), (N, bot)):
        for x, v in zip(xs, labels):
            body += (f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{c["on"]}" stroke="{c["ink"]}" stroke-width="2"/>'
                     f'<text class="b i" x="{x:.1f}" y="{y + 5}" text-anchor="middle" style="font-size:{12 if small else 14}px">{v}</text>')
    css = ('.e{animation:e 13s infinite both}@keyframes e{0%{stroke-dashoffset:100;opacity:1}5%,72%{stroke-dashoffset:0;opacity:1}78%,99.9%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:100;opacity:0}}'
           '.f{animation:f 13s infinite both}@keyframes f{0%,3%{opacity:0}5%,72%{opacity:1}78%,100%{opacity:0}}')
    return svg(w, h, "A labeling of K(5,5) found by the solver. Edges light up in order of weight and fill every slot from 22 to 46 exactly once.", css, body + slots, c)


# ---------------------------------------------------------------- the year

def year(c, w):
    """A hex dump of the year. Every byte is one day, and its value is that day's contributions."""
    data = json.loads((ROOT / "year.json").read_text())
    days, peak = data["days"], max(data["days"].values())
    small = w < 600
    left = 34 if small else 56
    pitch, row, bh = (w - left) / 31, (15 if small else 24), (12 if small else 20)
    body, order = "", sorted(days)
    for m in range(1, 13):
        y = (m - 1) * row
        body += f'<text x="0" y="{y + bh * .78:.1f}" style="font-size:{10 if small else 13}px">{calendar.month_abbr[m].lower()}</text>'
        for dd in range(1, calendar.monthrange(data["year"], m)[1] + 1):
            n = days.get(f"{m:02d}-{dd:02d}", 0)
            x = left + (dd - 1) * pitch
            mid, base = x + pitch / 2, y + bh * .76
            if small:
                body += f'<rect x="{x + 1:.1f}" y="{y}" width="{pitch - 2:.1f}" height="{bh}" rx="1.5" fill="{c["line"]}" fill-opacity=".38"/>'
            else:
                body += f'<text x="{mid:.1f}" y="{base:.1f}" text-anchor="middle" style="font-size:12px;fill:{c["line"]}">00</text>'
            if n:
                k = .28 + .72 * math.log(n + 1) / math.log(peak + 1)
                delay = order.index(f"{m:02d}-{dd:02d}") * .14
                ink = c["on"] if k > .62 else c["ink"]
                body += (f'<g class="d" style="animation-delay:{delay:.2f}s"><rect x="{x + 1:.1f}" y="{y}" width="{pitch - 2:.1f}" height="{bh}" rx="{1.5 if small else 2.5}" fill="{c["on"]}"/>'
                         f'<rect x="{x + 1:.1f}" y="{y}" width="{pitch - 2:.1f}" height="{bh}" rx="{1.5 if small else 2.5}" fill="{c["key"]}" fill-opacity="{k:.2f}"/>'
                         + ("" if small else f'<text class="b" x="{mid:.1f}" y="{base:.1f}" text-anchor="middle" style="font-size:12px;fill:{ink}">{n:02x}</text>') + "</g>")
    top = 12 * row + (24 if small else 34)
    commits = data["commits"]
    lab, num = (104, 34) if small else (150, 50)
    fs, step, thick = (11, 22, 9) if small else (14, 28, 12)
    full = w - lab - num
    for i, (name, n) in enumerate(commits.items()):
        y = top + i * step
        ln = full * n / max(commits.values())
        body += (f'<text class="{"" if i == len(commits) - 1 else "i"}" x="0" y="{y + thick * .92:.1f}" style="font-size:{fs}px">{name}</text>'
                 f'<rect class="bar" x="{lab}" y="{y}" width="{ln:.1f}" height="{thick}" rx="2" fill="{c["key"]}" style="animation-delay:{i * .18:.2f}s;transform-origin:{lab}px 0"/>'
                 f'<text class="b i" x="{lab + ln + 8:.1f}" y="{y + thick * .92:.1f}" style="font-size:{fs}px">{n}</text>')
    h = top + len(commits) * step - (step - thick) + 6
    css = ('.d{animation:d 16s infinite both}@keyframes d{0%{opacity:0}2%,90%{opacity:1}96%,100%{opacity:0}}'
           '.bar{animation:bar 16s cubic-bezier(.2,.8,.2,1) infinite both}@keyframes bar{0%{transform:scaleX(0)}9%,94%{transform:scaleX(1)}100%{transform:scaleX(0)}}')
    total = ", ".join(f"{k} {v}" for k, v in commits.items())
    return svg(w, h, f"A hex dump of {data['year']} with one byte per day. {sum(days.values())} contributions on {len(days)} days, {peak} on the busiest. Commits by project: {total}.", css, body, c)


def main():
    f = TTFont(ROOT / "fonts" / "martian-mono-latin-400-normal.woff2")
    adv = f["hmtx"]["a"][0] / f["head"].unitsPerEm
    global EM
    EM = adv
    for fn in (header, anchorgate, adce, kubeheal, seatl, year):
        for theme, colours in THEMES.items():
            for name, width in (("", 860), ("-small", 420)):
                (OUT / f"{fn.__name__}-{theme}{name}.svg").write_text(fn(colours, width), encoding="utf-8", newline="\n")
    print("advance", adv, sum(p.stat().st_size for p in OUT.glob("*.svg")) // 1024, "KB total")


if __name__ == "__main__":
    main()
