"""Builds the banner and the architecture diagrams (wide and mobile) from the shared dark palette.

Run:  python scripts/build_assets.py
"""

import math
from pathlib import Path

from theme import FONT, THEMES

ASSETS = Path(__file__).resolve().parent.parent / "assets"
T = THEMES["dark"]
SERIF = "Georgia, 'Times New Roman', serif"


def sprig(x, base, height, lean, opacity):
    """One lavender stem: a curved line with pairs of buds that taper to the tip."""
    tip_x, tip_y = x + lean, base - height
    ctrl_x, ctrl_y = x, base - height * 0.55

    def at(t):
        px = (1 - t) ** 2 * x + 2 * (1 - t) * t * ctrl_x + t**2 * tip_x
        py = (1 - t) ** 2 * base + 2 * (1 - t) * t * ctrl_y + t**2 * tip_y
        return px, py

    parts = [
        f'<path d="M{x} {base} Q{ctrl_x} {ctrl_y:.1f} {tip_x} {tip_y}" fill="none" '
        f'stroke="{T["accent2"]}" stroke-width="1.6" stroke-opacity=".55"/>'
    ]
    rows = 9
    for i in range(rows):
        f = i / (rows - 1)
        t = 0.46 + 0.52 * f
        px, py = at(t)
        nx, ny = at(min(t + 0.02, 1))
        angle = math.degrees(math.atan2(ny - py, nx - px)) + 90
        size = 1 - 0.5 * f
        fill = T["accent"] if i % 2 else T["accent2"]
        for side in (-1, 1):
            parts.append(
                f'<ellipse cx="0" cy="{-6 * size:.1f}" rx="{4.2 * size:.1f}" ry="{8.5 * size:.1f}" fill="{fill}" '
                f'transform="translate({px + side * 5 * size:.1f} {py:.1f}) rotate({angle + side * 34:.1f})"/>'
            )
    parts.append(f'<ellipse cx="{tip_x}" cy="{tip_y - 3}" rx="2.4" ry="5.5" fill="{T["accent"]}"/>')
    return f'<g opacity="{opacity}">' + "".join(parts) + "</g>"


def banner():
    sprigs = "\n    ".join(
        sprig(*s)
        for s in [
            (742, 270, 150, -34, 0.35),
            (922, 270, 158, 30, 0.35),
            (782, 270, 196, -22, 0.7),
            (886, 270, 188, 24, 0.7),
            (834, 270, 226, 4, 1),
        ]
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="260" viewBox="0 0 1000 260" role="img" aria-label="Selen, Software Engineering Student">
  <title>Selen, Software Engineering Student</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{T['bg1']}"/>
      <stop offset="1" stop-color="{T['bg2']}"/>
    </linearGradient>
    <radialGradient id="glow">
      <stop offset="0" stop-color="{T['accent2']}" stop-opacity=".26"/>
      <stop offset="1" stop-color="{T['accent2']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="card"><rect width="1000" height="260" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#card)">
    <rect width="1000" height="260" fill="url(#bg)"/>
    <circle cx="834" cy="130" r="250" fill="url(#glow)"/>
    {sprigs}
  </g>
  <text x="64" y="142" font-family="{SERIF}" font-size="92" fill="{T['text']}">Selen</text>
  <rect x="68" y="168" width="56" height="2" rx="1" fill="{T['accent']}"/>
  <text x="67" y="207" font-family="{FONT}" font-size="25" fill="{T['accent']}">Software Engineering Student</text>
  <rect x=".5" y=".5" width="999" height="259" rx="18" fill="none" stroke="{T['border']}"/>
</svg>
"""


def node(x, y, w, h, title, lines, strong=False):
    stroke = T["accent2"] if strong else T["border"]
    top = y + h / 2 - (len(lines) * 22) / 2 + 6
    text = f'<text x="{x + w / 2}" y="{top:.0f}" class="t">{title}</text>'
    for i, line in enumerate(lines):
        text += f'<text x="{x + w / 2}" y="{top + 24 + i * 21:.0f}" class="s">{line}</text>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{T["tile"]}" stroke="{stroke}"/>{text}'


def edge(x1, x2, y, above, below="", dashed=False):
    """A horizontal arrow from x1 to x2 with a label above (and optionally below) it."""
    d = 1 if x2 > x1 else -1
    mid = (x1 + x2) / 2
    out = (
        f'<path d="M{x1 + 6 * d} {y}H{x2 - 12 * d}" class="{"e live" if dashed else "e"}"/>'
        f'<path d="M{x2 - 14 * d} {y - 5}L{x2 - 5 * d} {y}L{x2 - 14 * d} {y + 5}Z" fill="{T["accent"]}"/>'
        f'<text x="{mid}" y="{y - 10}" class="l">{above}</text>'
    )
    if below:
        out += f'<text x="{mid}" y="{y + 21}" class="l">{below}</text>'
    return out


def architecture():
    # Route prefixes as mounted in ecommerce-backend/src/app.ts.
    modules = ["auth", "users", "product", "cart", "order"]
    chips = "".join(
        f'<text x="520" y="{226 + i * 22}" class="m">/{m}</text>' for i, m in enumerate(modules)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="376" viewBox="0 0 1000 376" role="img" aria-labelledby="title desc">
  <title id="title">VELO Beauty architecture</title>
  <desc id="desc">The Storefront and the CRM Dashboard both call the Backend API over REST. The API pushes live stock updates to the Storefront over Socket.IO, stores data in MongoDB, keeps product images in Cloudinary and sends email codes with Nodemailer.</desc>
  <style>
    text {{ font-family: {FONT}; text-anchor: middle; }}
    .c {{ font-size: 15px; font-weight: 600; fill: {T['muted']}; }}
    .t {{ font-size: 20px; font-weight: 600; fill: {T['text']}; }}
    .s {{ font-size: 15px; fill: {T['muted']}; }}
    .m {{ font-size: 15px; fill: {T['accent']}; font-family: ui-monospace, Consolas, Menlo, monospace; }}
    .l {{ font-size: 14px; fill: {T['accent']}; }}
    .e {{ stroke: {T['accent']}; stroke-width: 1.6; fill: none; }}
    .live {{ stroke-dasharray: 5 5; animation: flow 1.2s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -20; }} }}
    @media (prefers-reduced-motion: reduce) {{ .live {{ animation: none; }} }}
  </style>
  <rect x=".5" y=".5" width="999" height="375" rx="18" fill="{T['bg1']}" stroke="{T['border']}"/>
  <text x="150" y="42" class="c">Clients</text>
  <text x="520" y="42" class="c">Server</text>
  <text x="870" y="42" class="c">Data and services</text>
  {node(30, 64, 240, 124, "Storefront", ["Next.js, Redux Toolkit", "for customers"])}
  {node(30, 220, 240, 124, "CRM Dashboard", ["Next.js, Recharts", "for administrators"])}
  <rect x="410" y="64" width="220" height="280" rx="12" fill="{T['tile']}" stroke="{T['accent2']}"/>
  <text x="520" y="112" class="t">Backend API</text>
  <text x="520" y="138" class="s">Node.js, Express</text>
  <text x="520" y="159" class="s">TypeScript, JWT auth</text>
  <path d="M440 186H600" stroke="{T['border']}"/>
  {chips}
  {node(770, 64, 200, 80, "MongoDB", ["application data"])}
  {node(770, 164, 200, 80, "Cloudinary", ["product images"])}
  {node(770, 264, 200, 80, "Email", ["verification, 2FA codes"])}
  {edge(270, 410, 102, "REST")}
  {edge(410, 270, 146, "Socket.IO", "live stock", dashed=True)}
  {edge(270, 410, 282, "REST")}
  {edge(630, 770, 104, "Mongoose")}
  {edge(630, 770, 204, "Uploads")}
  {edge(630, 770, 304, "Nodemailer")}
</svg>
"""


def vertical_edge(x, y1, y2, label="", dashed=False):
    """A vertical arrow from y1 to y2 with an optional label to its right."""
    d = 1 if y2 > y1 else -1
    out = (
        f'<path d="M{x} {y1 + 6 * d}V{y2 - 12 * d}" class="{"e live" if dashed else "e"}"/>'
        f'<path d="M{x - 5} {y2 - 14 * d}L{x} {y2 - 5 * d}L{x + 5} {y2 - 14 * d}Z" fill="{T["accent"]}"/>'
    )
    if label:
        out += f'<text x="{x + 11}" y="{(y1 + y2) / 2 + 5:.0f}" class="l">{label}</text>'
    return out


def architecture_mobile():
    """The same diagram stacked top to bottom, so its text stays readable on a phone."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="478" viewBox="0 0 400 478" role="img" aria-label="VELO Beauty architecture">
  <title>VELO Beauty architecture</title>
  <style>
    text {{ font-family: {FONT}; text-anchor: middle; }}
    .t {{ font-size: 18px; font-weight: 600; fill: {T['text']}; }}
    .s {{ font-size: 14px; fill: {T['muted']}; }}
    .m {{ font-size: 13.5px; fill: {T['accent']}; font-family: ui-monospace, Consolas, Menlo, monospace; }}
    .l {{ font-size: 14px; fill: {T['accent']}; text-anchor: start; }}
    .e {{ stroke: {T['accent']}; stroke-width: 1.6; fill: none; }}
    .live {{ stroke-dasharray: 5 5; animation: flow 1.2s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -20; }} }}
    @media (prefers-reduced-motion: reduce) {{ .live {{ animation: none; }} }}
  </style>
  <rect x=".5" y=".5" width="399" height="477" rx="16" fill="{T['bg1']}" stroke="{T['border']}"/>
  {node(16, 16, 176, 96, "Storefront", ["Next.js", "for customers"])}
  {node(208, 16, 176, 96, "CRM Dashboard", ["Next.js", "for administrators"])}
  {vertical_edge(44, 112, 192, "REST")}
  {vertical_edge(116, 192, 112, "Live stock", dashed=True)}
  {vertical_edge(296, 112, 192, "REST")}
  <rect x="16" y="192" width="368" height="112" rx="12" fill="{T['tile']}" stroke="{T['accent2']}"/>
  <text x="200" y="226" class="t">Backend API</text>
  <text x="200" y="250" class="s">Node.js, Express, TypeScript, JWT auth</text>
  <text x="200" y="282" class="m">/auth /users /product /cart /order</text>
  {vertical_edge(74, 304, 366)}
  {vertical_edge(200, 304, 366)}
  {vertical_edge(326, 304, 366)}
  {node(16, 366, 116, 96, "MongoDB", ["app data", "Mongoose"])}
  {node(142, 366, 116, 96, "Cloudinary", ["product", "images"])}
  {node(268, 366, 116, 96, "Email", ["2FA codes", "Nodemailer"])}
</svg>
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner(), encoding="utf-8", newline="\n")
    (ASSETS / "architecture.svg").write_text(architecture(), encoding="utf-8", newline="\n")
    (ASSETS / "architecture-mobile.svg").write_text(architecture_mobile(), encoding="utf-8", newline="\n")
    print("wrote banner and architecture SVGs to", ASSETS)


if __name__ == "__main__":
    main()
