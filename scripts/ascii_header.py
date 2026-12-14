"""Generate assets/header.svg: an animated terminal with a spinning ASCII donut
and a neofetch-style card. Pure SVG + CSS, so it animates inside a GitHub README.

Run:  python3 scripts/ascii_header.py
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "header.svg"

# ---- donut frames (a1k0n's donut.c, done in Python) -------------------------
COLS, ROWS = 42, 21
FRAMES = 48
SHADES = ".,-~:;=!*#$@"


def donut(a: float, b: float) -> list[str]:
    out = [" "] * (COLS * ROWS)
    zbuf = [0.0] * (COLS * ROWS)
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
    for j in range(0, 628, 6):
        ct, st = math.cos(j / 100), math.sin(j / 100)
        for i in range(0, 628, 2):
            cp, sp = math.cos(i / 100), math.sin(i / 100)
            h = ct + 2
            d = 1 / (sp * h * sa + st * ca + 5)
            t = sp * h * ca - st * sa
            x = int(COLS / 2 + 24 * d * (cp * h * cb - t * sb))
            y = int(ROWS / 2 + 12 * d * (cp * h * sb + t * cb))
            n = int(8 * ((st * sa - sp * ct * ca) * cb - sp * ct * sa - st * ca - cp * ct * sb))
            o = x + COLS * y
            if 0 <= y < ROWS and 0 <= x < COLS and d > zbuf[o]:
                zbuf[o] = d
                out[o] = SHADES[max(n, 0)]
    return ["".join(out[r * COLS:(r + 1) * COLS]).rstrip() for r in range(ROWS)]


# ---- layout -----------------------------------------------------------------
W, H = 900, 420
FONT = 14
LH = 17
DUR = 3.6  # seconds per full loop
DONUT_X, DONUT_Y = 28, 72
INFO_X = 430

BG, FG, DIM = "#1a1b26", "#c0caf5", "#565f89"
BLUE, PURPLE, CYAN, GREEN, YELLOW, RED, ORANGE = (
    "#7aa2f7", "#bb9af7", "#7dcfff", "#9ece6a", "#e0af68", "#f7768e", "#ff9e64")

# Commands that take turns at the bottom prompt.
COMMANDS = [
    "python train.py --epochs 50 --lr 3e-4",
    "git commit -m \"it works on my machine\"",
    "claude \"why is the loss nan\"",
    "docker compose up --build",
    "pip install -r requirements.txt",
    "onnx export model.pt --to phone",
]
CMD_DUR = 3.0 * len(COMMANDS)

INFO = [
    ("Role", "ML engineer · tinkerer · builder"),
    ("Location", "Dar es Salaam, Tanzania (UTC+3)"),
    ("Shell", "python, typescript, a little dart"),
    ("Interests", "deep learning, LLM agents, MCP,"),
    ("", "on-device AI, tools people use"),
    ("Currently", "teaching agents to know their limits"),
    ("Speaks", "English, Kiswahili"),
    ("Stack", "pytorch, fastapi, flutter, next.js"),
    ("Motto", "models should ship, not just score"),
]


def build() -> str:
    parts: list[str] = []
    p = parts.append
    step = 100 / FRAMES
    p(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-label="Isaack Joshua: a terminal showing a spinning ASCII donut and a profile card">')
    p(f"""<defs>
  <linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{DONUT_X}" y1="{DONUT_Y}" x2="{DONUT_X + 360}" y2="{DONUT_Y + 340}">
    <stop offset="0" stop-color="{CYAN}"><animate attributeName="stop-color" values="{CYAN};{PURPLE};{RED};{CYAN}" dur="9s" repeatCount="indefinite"/></stop>
    <stop offset="0.5" stop-color="{BLUE}"/>
    <stop offset="1" stop-color="{PURPLE}"><animate attributeName="stop-color" values="{PURPLE};{RED};{YELLOW};{PURPLE}" dur="9s" repeatCount="indefinite"/></stop>
  </linearGradient>
  <linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
</defs>
<style>
  text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "DejaVu Sans Mono", "Liberation Mono", monospace; font-size: {FONT}px; white-space: pre; }}
  .f {{ opacity: 0; animation: f {DUR}s step-end infinite; }}
  @keyframes f {{ 0% {{ opacity: 1 }} {step:.4f}% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
  .m {{ opacity: 0; animation: m {CMD_DUR}s step-end infinite; }}
  @keyframes m {{ 0% {{ opacity: 1 }} {100 / len(COMMANDS):.4f}% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
  .c {{ animation: blink 1s step-end infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  .k {{ fill: {BLUE}; font-weight: 700 }} .v {{ fill: {FG} }} .d {{ fill: {DIM} }}
</style>""")
    # window
    p(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{BG}" stroke="#2f3549" stroke-width="2"/>')
    p(f'<path d="M1 13a12 12 0 0 1 12-12h{W - 26}a12 12 0 0 1 12 12v23H1z" fill="#16161e"/>')
    for i, col in enumerate((RED, YELLOW, GREEN)):
        p(f'<circle cx="{24 + i * 20}" cy="19" r="6" fill="{col}"/>')
    p(f'<text x="{W / 2}" y="24" text-anchor="middle" class="d">isaack@dar-es-salaam: ~</text>')
    p(f'<text x="{DONUT_X}" y="{DONUT_Y - 14}"><tspan fill="{GREEN}">➜</tspan><tspan fill="{CYAN}">  ~ </tspan>'
      f'<tspan fill="{FG}">neofetch --ascii donut</tspan></text>')

    # donut frames
    p('<g fill="url(#g)">')
    for k in range(FRAMES):
        a = 2 * math.pi * k / FRAMES
        b = 2 * math.pi * 2 * k / FRAMES
        lines = donut(a + 1.0, b)
        delay = DUR * k / FRAMES
        p(f'<g class="f" style="animation-delay:{delay:.3f}s">')
        for r, line in enumerate(lines):
            if line.strip():
                p(f'<text x="{DONUT_X}" y="{DONUT_Y + 4 + r * LH}">{escape(line)}</text>')
        p("</g>")
    p("</g>")

    # info card
    y = DONUT_Y + 6
    p(f'<g><text x="{INFO_X}" y="{y}" font-weight="700" style="font-size:22px" fill="url(#t)">Isaack Joshua</text></g>')
    y += 24
    p(f'<g><text x="{INFO_X}" y="{y}" class="d">{"─" * 40}</text></g>')
    for key, val in INFO:
        y += 24
        label = f"{key}:" if key else ""
        p(f'<g><text x="{INFO_X}" y="{y}">'
          f'<tspan class="k">{escape(label):<11}</tspan><tspan class="v">{escape(val)}</tspan></text></g>')
    # palette blocks
    y += 22
    p(f'<g>')
    for i, col in enumerate((RED, ORANGE, YELLOW, GREEN, CYAN, BLUE, PURPLE, FG)):
        p(f'<rect x="{INFO_X + i * 30}" y="{y}" width="26" height="14" rx="2" fill="{col}"/>')
    p("</g>")
    # prompt: commands take turns, cursor blinks after each one
    y += 46
    p(f'<text x="{INFO_X}" y="{y}"><tspan fill="{GREEN}">➜</tspan><tspan fill="{CYAN}">  ~ </tspan></text>')
    for i, cmd in enumerate(COMMANDS):
        p(f'<g class="m" style="animation-delay:{i * CMD_DUR / len(COMMANDS):.2f}s">'
          f'<text x="{INFO_X + 46}" y="{y}" class="v">{escape(cmd)}</text>'
          f'<rect class="c" x="{INFO_X + 46 + len(cmd) * 8.43 + 3:.1f}" y="{y - 13}" width="9" height="17" fill="{FG}"/></g>')
    p("</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB)")
