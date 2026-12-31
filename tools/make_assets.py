"""Builds the profile's SVGs. Self-hosted, so nothing depends on a third-party render service."""
import math
import pathlib

OUT = pathlib.Path(__file__).parent.parent / "assets"
OUT.mkdir(exist_ok=True)
SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace'
W = 1000


def wave(base, amp, length, phase, bottom, flip=False):
    """One wave, drawn two periods wider than the banner so it can slide and loop."""
    pts = []
    x = -length
    while x <= W + length:
        pts.append(f"{x:.0f},{base + amp * math.sin(2 * math.pi * x / length + phase):.1f}")
        x += 20
    edge = 0 if flip else bottom
    return f"M{-length},{edge} L" + " L".join(pts) + f" L{W + length},{edge} Z"


def slide(length, dur, animated):
    if not animated:
        return ""
    return (f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{length} 0" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


GRAD = ('<linearGradient id="g" x1="0" x2="1" y1="0" y2="0.35">'
        '<stop offset="0" stop-color="#2a1a5e"/><stop offset="0.55" stop-color="#6e4fc4"/>'
        '<stop offset="1" stop-color="#a88ff0"/></linearGradient>')


def banner(animated):
    h = 230
    hexrow = "00 00 00 00 00 00 00 00  "
    rows = "".join(
        f'<text x="24" y="{34 + i * 24}" xml:space="preserve">0x{i * 16:04x}  {hexrow * 4}</text>' for i in range(8))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">
<title id="t">Pranav V. nullpointerx0: every address starts at zero.</title>
<defs>{GRAD}<clipPath id="c"><rect width="{W}" height="{h}"/></clipPath></defs>
<g clip-path="url(#c)">
<path fill="url(#g)" d="M0 0H{W}V{h}H0Z"/>
<g fill="#fff" fill-opacity="0.09" font-family='{MONO}' font-size="17">{rows}</g>
<text x="500" y="106" text-anchor="middle" fill="#fff" font-family='{SANS}' font-size="70" font-weight="700" letter-spacing="-1.5">Pranav V</text>
<text x="500" y="146" text-anchor="middle" fill="#fff" font-family='{MONO}' font-size="20">*nullpointerx0 = every address starts at zero</text>
<path fill="#160c38" fill-opacity="0.35" d="{wave(188, 11, 500, 0, h)}">{slide(500, 16, animated)}</path>
<path fill="#160c38" fill-opacity="0.45" d="{wave(203, 9, 1000, 1.6, h)}">{slide(1000, 26, animated)}</path>
</g></svg>'''


def footer(animated):
    h = 110
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">
<title id="t">Process exited with code 0.</title>
<defs>{GRAD}<clipPath id="c"><rect width="{W}" height="{h}"/></clipPath></defs>
<g clip-path="url(#c)">
<path fill="url(#g)" fill-opacity="0.55" d="{wave(24, 9, 500, 0, h)}">{slide(500, 16, animated)}</path>
<path fill="url(#g)" d="{wave(38, 8, 1000, 1.6, h)}"/>
<text x="500" y="82" text-anchor="middle" fill="#fff" font-family='{MONO}' font-size="18">Process exited with code 0</text>
</g></svg>'''


LINES = [
    "Dereferencing null since 0x00.",
    "Detecting threats in encrypted traffic.",
    "My homelab has better uptime than my sleep.",
    "Proving access rules before they ship.",
    "Containing ransomware in Kubernetes.",
    "Currently watching: packets and donghua.",
]


def typing(color, animated):
    cw, h, hold, step = 13.2, 50, 2.0, 0.055
    if not animated:
        n = len(LINES[1]) * cw
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img">'
                f'<title>{LINES[1]}</title><text x="{(W - n) / 2:.1f}" y="32" textLength="{n:.1f}" fill="{color}" '
                f"font-family='{MONO}' font-size=\"22\" font-weight=\"600\">{LINES[1]}</text></svg>")
    spans = [len(s) * step + hold + len(s) * step / 2 + 0.4 for s in LINES]
    total = sum(spans)
    body, defs, t0 = [], [], 0.0
    for i, s in enumerate(LINES):
        n, x0 = len(s), (W - len(s) * cw) / 2
        frames = [(0.0, 0)] if t0 > 0 else []
        frames += [(t0 + k * step, k) for k in range(n + 1)]
        t1 = t0 + n * step + hold
        frames += [(t1 + (n - k) * step / 2, k) for k in range(n - 1, -1, -1)]
        keys = ";".join(f"{t / total:.5f}" for t, _ in frames)
        widths = ";".join(f"{k * cw:.1f}" for _, k in frames)
        curs = ";".join(f"{x0 + k * cw + 3:.1f}" for _, k in frames)
        anim = f'keyTimes="{keys}" dur="{total:.2f}s" calcMode="discrete" repeatCount="indefinite"'
        defs.append(f'<clipPath id="l{i}"><rect x="{x0:.1f}" y="0" width="0" height="{h}">'
                    f'<animate attributeName="width" values="{widths}" {anim}/></rect></clipPath>')
        a, b = t0 / total, min((t0 + spans[i]) / total, 1)
        if i == 0:
            vis, vk = "1;0", f"0;{b:.5f}"
        elif i == len(LINES) - 1:
            vis, vk = "0;1", f"0;{a:.5f}"
        else:
            vis, vk = "0;1;0", f"0;{a:.5f};{b:.5f}"
        body.append(f'<text clip-path="url(#l{i})" x="{x0:.1f}" y="32" textLength="{n * cw:.1f}">{s}</text>'
                    f'<rect x="{x0:.1f}" y="13" width="2.5" height="24" opacity="0">'
                    f'<animate attributeName="x" values="{curs}" {anim}/>'
                    f'<animate attributeName="opacity" values="{vis}" keyTimes="{vk}" dur="{total:.2f}s" '
                    f'calcMode="discrete" repeatCount="indefinite"/></rect>')
        t0 += spans[i]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">'
            f'<title id="t">{" ".join(LINES)}</title><defs>{"".join(defs)}</defs>'
            f"<g fill=\"{color}\" font-family='{MONO}' font-size=\"22\" font-weight=\"600\">{''.join(body)}</g></svg>")


for name, text in {
    "banner.svg": banner(True), "banner-still.svg": banner(False),
    "footer.svg": footer(True), "footer-still.svg": footer(False),
    "typing-dark.svg": typing("#a88ff0", True), "typing-light.svg": typing("#6e4fc4", True),
    "typing-still.svg": typing("#8b6cf0", False),
}.items():
    (OUT / name).write_text(text, encoding="utf-8")
