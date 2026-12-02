"""Generate assets/header.svg: a PCB with an animated signal flow.

Story of one 4.8 s loop: three data packets leave connector J1, run along the
traces into the IC (its pins flash as they land), the IC "processes" (package
outline glows), then three packets leave on the right and light LEDs D1-D3.
Everything is SMIL on one shared clock, so it stays in sync and loops cleanly.

Usage: python scripts/make_header.py assets/header.svg
"""
import sys

T = 4.8                              # loop length (s)
W, H = 900, 240
BOARD, GRID, COPPER, PAD = "#0d3b2c", "#1f5c45", "#b8892e", "#c9a24a"
SILK, GLOW, PIN = "#e9efe9", "#ffd77a", "#c9c9c9"


def f(t):
    """seconds -> keyTime fraction, clamped to [0, 1]."""
    return max(0.0, min(1.0, t / T))


def keytimes(*ts):
    return ";".join(f"{f(t):.4f}" for t in ts)


# (path, start, travel) -- inputs end on left pins, outputs start on right pins
INPUTS = [
    ("M34 50 H120 L150 80 H276", 0.00, 1.10, 80),
    ("M34 120 H276", 0.25, 1.00, 120),
    ("M34 190 H110 L140 160 H276", 0.50, 1.10, 160),
]
OUTPUTS = [
    ("M624 80 H740 L770 50 H812", 2.00, 0.90, 80, 50, "#ff5a4f"),
    ("M624 120 H812", 2.25, 0.80, 120, 120, "#ffc94a"),
    ("M624 160 H750 L780 190 H812", 2.50, 0.90, 160, 190, "#4fe08a"),
]


def packet(path, start, travel):
    end = start + travel
    eps = 0.02
    kt = keytimes(0, start, end, T)
    op_kt = keytimes(0, start, start + eps, end - eps, end, T)
    return f'''
  <path d="{path}" pathLength="100" fill="none" stroke="{GLOW}" stroke-width="3.2" stroke-linecap="round"
        stroke-dasharray="22 200" stroke-dashoffset="22" filter="url(#glow)">
    <animate attributeName="stroke-dashoffset" dur="{T}s" repeatCount="indefinite" calcMode="linear"
             values="22;22;-100;-100" keyTimes="{kt}"/>
  </path>
  <g opacity="0">
    <circle r="9" fill="url(#halo)"/>
    <circle r="3.2" fill="#fff6d8"/>
    <animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" path="{path}"
                   keyPoints="0;0;1;1" keyTimes="{kt}"/>
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
             values="0;0;1;1;0;0" keyTimes="{op_kt}"/>
  </g>'''


def pin_flash(x, y, at):
    kt = keytimes(0, at - 0.02, at, at + 0.35, T)
    return f'''
  <rect x="{x}" y="{y-4}" width="16" height="8" fill="{PIN}">
    <animate attributeName="fill" dur="{T}s" repeatCount="indefinite"
             values="{PIN};{PIN};#fff1b8;{PIN};{PIN}" keyTimes="{kt}"/>
  </rect>'''


def led(x, y, color, on_at, name):
    off_at = T - 0.35
    kt = keytimes(0, on_at - 0.02, on_at, off_at, off_at + 0.25, T)
    return f'''
  <g transform="translate({x} {y})">
    <rect x="0" y="-5" width="8" height="10" rx="1" fill="{PAD}"/>
    <rect x="24" y="-5" width="8" height="10" rx="1" fill="{PAD}"/>
    <circle cx="16" cy="0" r="16" fill="{color}" opacity="0">
      <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
               values="0;0;.35;.35;0;0" keyTimes="{kt}"/>
    </circle>
    <circle cx="16" cy="0" r="5.5" fill="#3a1c18">
      <animate attributeName="fill" dur="{T}s" repeatCount="indefinite"
               values="#3a1c18;#3a1c18;{color};{color};#3a1c18;#3a1c18" keyTimes="{kt}"/>
    </circle>
    <text class="silk" x="4" y="-10" font-size="10">{name}</text>
  </g>'''


def build():
    o = []
    a = o.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Jacopo Garau - Electronics Engineer">
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="0.8" fill="{GRID}"/>
    </pattern>
    <linearGradient id="chip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2a2a2a"/><stop offset="1" stop-color="#151515"/>
    </linearGradient>
    <radialGradient id="halo">
      <stop offset="0" stop-color="{GLOW}" stop-opacity=".9"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .cu   {{ fill: none; stroke: {COPPER}; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }}
      .via  {{ fill: {PAD}; stroke: {BOARD}; stroke-width: 2.5; }}
      .silk {{ fill: {SILK}; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
      .clk  {{ fill: none; stroke: {GLOW}; stroke-width: 2; stroke-dasharray: 2 6; animation: clk .5s linear infinite; }}
      @keyframes clk {{ to {{ stroke-dashoffset: -8; }} }}
      @media (prefers-reduced-motion: reduce) {{ .clk {{ animation: none; }} }}
    </style>
  </defs>

  <rect width="{W}" height="{H}" rx="14" fill="{BOARD}"/>
  <rect width="{W}" height="{H}" rx="14" fill="url(#grid)"/>
  <rect x="6" y="6" width="888" height="228" rx="10" fill="none" stroke="{SILK}" stroke-opacity=".25" stroke-dasharray="4 6"/>''')

    # connector J1 (left edge)
    a('  <g>')
    for y in (50, 85, 120, 155, 190):
        a(f'    <rect x="18" y="{y-8}" width="16" height="16" rx="2" fill="{PAD}"/><circle cx="26" cy="{y}" r="3.5" fill="{BOARD}"/>')
    a(f'    <text class="silk" x="18" y="30" font-size="10">J1</text>\n  </g>')

    # static copper
    for p, *_ in INPUTS:
        a(f'  <path class="cu" d="{p}"/>')
    for p, *_ in OUTPUTS:
        a(f'  <path class="cu" d="{p}"/>')
    # decorative stubs into the unused pins + J1 pins
    a('  <path class="cu" d="M34 85 H70 L85 100 H276"/>')
    a('  <path class="cu" d="M34 155 H70 L85 140 H276"/>')
    a('  <path class="cu" d="M624 100 H690"/><path class="cu" d="M624 140 H690"/>')
    # crystal Y1 below the chip, clocked
    a('  <path class="cu" d="M370 200 V222 H312"/><path class="cu" d="M410 200 V222 H452"/>')
    a('  <path class="clk" d="M370 200 V222 H312"/><path class="clk" d="M410 200 V222 H452"/>')
    a(f'''  <g transform="translate(232 211)">
    <rect x="0" y="0" width="80" height="22" rx="11" fill="#9aa3a8" stroke="#5f686d" stroke-width="2"/>
    <text class="silk" x="40" y="15" font-size="10" text-anchor="middle" fill="#1d2326">16.000</text>
    <text class="silk" x="-18" y="15" font-size="10">Y1</text>
  </g>''')

    for x, y in [(120, 50), (200, 120), (110, 190), (690, 100), (690, 140), (770, 50), (780, 190)]:
        a(f'  <circle class="via" cx="{x}" cy="{y}" r="6"/>')

    # passives
    a(f'''  <g transform="translate(205 31)">
    <rect x="0" y="0" width="10" height="14" rx="1.5" fill="{PAD}"/><rect x="10" y="2" width="16" height="10" fill="#3b2a1a"/>
    <rect x="26" y="0" width="10" height="14" rx="1.5" fill="{PAD}"/><text class="silk" x="6" y="-6" font-size="10">R1</text>
  </g>
  <g transform="translate(470 210)">
    <rect x="0" y="0" width="10" height="14" rx="1.5" fill="{PAD}"/><rect x="10" y="2" width="16" height="10" fill="#b9a27a"/>
    <rect x="26" y="0" width="10" height="14" rx="1.5" fill="{PAD}"/><text class="silk" x="42" y="12" font-size="10">C1</text>
  </g>''')

    # packets
    for p, s, tr, _ in INPUTS:
        a(packet(p, s, tr))
    for p, s, tr, *_ in OUTPUTS:
        a(packet(p, s, tr))

    # IC: pins (flash on arrival / departure), body, processing glow
    arrive = {pin_y: s + tr for _, s, tr, pin_y in INPUTS}
    depart = {pin_y: s for _, s, _, pin_y, *_ in OUTPUTS}
    for y in (80, 100, 120, 140, 160):
        a(pin_flash(276, y, arrive[y]) if y in arrive else f'  <rect x="276" y="{y-4}" width="16" height="8" fill="{PIN}"/>')
        a(pin_flash(608, y, depart[y]) if y in depart else f'  <rect x="608" y="{y-4}" width="16" height="8" fill="{PIN}"/>')
    for x in (370, 410):
        a(f'  <rect x="{x-4}" y="198" width="8" height="10" fill="{PIN}"/>')
    proc = keytimes(0, 1.15, 1.6, 2.1, 2.5, T)
    a(f'''
  <rect x="290" y="40" width="320" height="160" rx="8" fill="url(#chip)" stroke="#000" stroke-width="2"/>
  <rect x="290" y="40" width="320" height="160" rx="8" fill="none" stroke="{GLOW}" stroke-width="2.5" opacity="0" filter="url(#glow)">
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;.9;.9;0;0" keyTimes="{proc}"/>
  </rect>
  <circle cx="310" cy="60" r="5" fill="#0c0c0c" stroke="#3a3a3a"/>
  <text class="silk" x="450" y="98" font-size="30" font-weight="700" text-anchor="middle" letter-spacing="2">JACOPO GARAU</text>
  <text class="silk" x="450" y="128" font-size="15" text-anchor="middle" fill-opacity=".85" letter-spacing="3">ELECTRONICS ENGINEER</text>
  <text class="silk" x="450" y="170" font-size="12" text-anchor="middle" fill-opacity=".55">JG-2026 · PCB · EMBEDDED · POWER</text>
  <text class="silk" x="450" y="188" font-size="10" text-anchor="middle" fill-opacity=".4">MADE IN PADOVA · IT</text>''')
    # activity dots on the die, lit one after another while processing
    for i in range(6):
        t0 = 1.2 + i * 0.15
        kt = keytimes(0, t0, t0 + 0.05, 2.4, 2.6, T)
        a(f'''  <rect x="{575 - (5 - i) * 9}" y="183" width="5" height="5" rx="1" fill="#3a3a3a">
    <animate attributeName="fill" dur="{T}s" repeatCount="indefinite" values="#3a3a3a;#3a3a3a;{GLOW};{GLOW};#3a3a3a;#3a3a3a" keyTimes="{kt}"/>
  </rect>''')

    # LEDs on the right, lit by the outgoing packets
    for i, (_, s, tr, _, ly, col) in enumerate(OUTPUTS):
        a(led(812, ly, col, s + tr, f"D{i+1}"))

    a(f'''
  <text class="silk" x="24" y="226" font-size="10" fill-opacity=".55">REV 2026.12</text>
  <text class="silk" x="876" y="226" font-size="10" fill-opacity=".55" text-anchor="end">github.com/proxjack</text>
</svg>''')
    return "\n".join(o)


if __name__ == "__main__":
    with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build())
    print("wrote", sys.argv[1])
