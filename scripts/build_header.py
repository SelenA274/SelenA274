"""Builds the animated header and footer SVGs in assets/ (light + dark).

Run:  python scripts/build_header.py
"""

from pathlib import Path

from theme import FONT, THEMES

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

NAME = "Selen Amasha"
ROLES = [
    "Full-Stack Web Developer",
    "Flutter Mobile Developer",
    "Student @ Kinneret Academic College",
]

# One wave period is 1000 units wide, so shifting by -1000 loops seamlessly.
WAVE = "M0 {y} Q 250 {up} 500 {y} T 1000 {y} T 1500 {y} T 2000 {y} V {bottom} H 0 Z"


def wave(y, amp, bottom):
    return WAVE.format(y=y, up=y - amp, bottom=bottom)


def header(t):
    roles = "\n".join(
        f'    <text class="role r{i}" x="500" y="186" text-anchor="middle">{r}</text>'
        for i, r in enumerate(ROLES)
    )
    n = len(ROLES)
    cycle = 4 * n
    delays = "\n".join(f"    .r{i} {{ animation-delay: {i * 4}s; }}" for i in range(n))
    share = 100 / n
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="280" viewBox="0 0 1000 280" role="img" aria-label="{NAME} - {', '.join(ROLES)}">
  <title>{NAME}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/>
      <stop offset="1" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="wv" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['accent2']}"/>
      <stop offset="1" stop-color="{t['accent']}"/>
    </linearGradient>
    <radialGradient id="orb">
      <stop offset="0" stop-color="{t['accent2']}" stop-opacity="{t['orb']}"/>
      <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="card"><rect width="1000" height="280" rx="22"/></clipPath>
  </defs>
  <style>
    .orb {{ animation: float 14s ease-in-out infinite; }}
    .o2 {{ animation-duration: 18s; animation-direction: reverse; }}
    @keyframes float {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(40px,-18px); }} }}
    .hi {{ font: 500 18px {FONT}; fill: {t['muted']}; letter-spacing: 4px; opacity: 0; animation: rise 1s ease-out .1s forwards; }}
    .name {{ font: 700 60px {FONT}; fill: {t['text']}; letter-spacing: -1px; opacity: 0; animation: rise 1.2s ease-out .3s forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .role {{ font: 500 23px {FONT}; fill: {t['accent']}; opacity: 0; animation: cycle {cycle}s ease-in-out infinite; }}
{delays}
    @keyframes cycle {{
      0% {{ opacity: 0; transform: translateY(8px); }}
      {share * 0.12:.1f}%, {share * 0.85:.1f}% {{ opacity: 1; transform: translateY(0); }}
      {share:.1f}%, 100% {{ opacity: 0; transform: translateY(-8px); }}
    }}
    .w1 {{ animation: drift 16s linear infinite; }}
    .w2 {{ animation: drift 11s linear infinite reverse; }}
    @keyframes drift {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1000px); }} }}
  </style>
  <g clip-path="url(#card)">
    <rect width="1000" height="280" fill="url(#bg)"/>
    <circle class="orb" cx="180" cy="70" r="170" fill="url(#orb)"/>
    <circle class="orb o2" cx="860" cy="120" r="190" fill="url(#orb)"/>
    <path class="w1" d="{wave(242, 26, 280)}" fill="url(#wv)" opacity=".18"/>
    <path class="w2" d="{wave(254, 16, 280)}" fill="url(#wv)" opacity=".38"/>
    <text class="hi" x="500" y="82" text-anchor="middle">HI THERE, I&#8217;M</text>
    <text class="name" x="500" y="146" text-anchor="middle">{NAME}</text>
{roles}
  </g>
  <rect x=".5" y=".5" width="999" height="279" rx="22" fill="none" stroke="{t['border']}"/>
</svg>
"""


def footer(t):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="90" viewBox="0 0 1000 90" role="img" aria-label="footer wave">
  <defs>
    <linearGradient id="wv" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['accent']}"/>
      <stop offset="1" stop-color="{t['accent2']}"/>
    </linearGradient>
    <clipPath id="c"><rect width="1000" height="90" rx="22"/></clipPath>
  </defs>
  <style>
    .w1 {{ animation: drift 16s linear infinite; }}
    .w2 {{ animation: drift 11s linear infinite reverse; }}
    @keyframes drift {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1000px); }} }}
  </style>
  <g clip-path="url(#c)">
    <path class="w1" d="{wave(52, 20, 90)}" fill="url(#wv)" opacity=".22"/>
    <path class="w2" d="{wave(64, 12, 90)}" fill="url(#wv)" opacity=".4"/>
  </g>
</svg>
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(footer(t), encoding="utf-8")
    print("wrote header/footer SVGs to", ASSETS)


if __name__ == "__main__":
    main()
