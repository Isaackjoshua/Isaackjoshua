"""Generate assets/header.svg: an animated terminal with an ASCII koi pond next to a
neofetch-style card. Pure SVG + CSS, so it animates inside a GitHub README.

Run:  python3 scripts/ascii_header.py                 (writes assets/header.svg)
      python3 scripts/ascii_header.py --still N OUT   (frame N as a static SVG, for previews)

How the koi move (from swimming studies of carp/koi):
  * a travelling wave runs head -> tail; its amplitude grows steeply toward the tail,
    and at cruising speed the head barely moves
  * burst-and-coast: a few quick tail beats, then a long glide with the tail nearly still
  * turns bend the whole body into a C, because the body follows the path the head took
  * pectoral fins flare out to steer and brake while gliding, and tuck in during a burst
"""
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "header.svg"

# ---- canvas -----------------------------------------------------------------
W, H = 900, 562
FPS = 12
DUR = 16.0                     # seconds per seamless loop
FRAMES = int(FPS * DUR)

# pond, drawn as an ASCII grid
PX0, PY0 = 18, 62              # top-left of the grid (px)
CW, LH = 4.82, 8.0             # cell width / line height for an 8px monospace font
COLS, ROWS = 179, 35
POND_W, POND_H = COLS * CW, ROWS * LH

BG, FG, DIM = "#1a1b26", "#c0caf5", "#565f89"
BLUE, PURPLE, CYAN, GREEN, YELLOW, RED, ORANGE = (
    "#7aa2f7", "#bb9af7", "#7dcfff", "#9ece6a", "#e0af68", "#f7768e", "#ff9e64")

# koi colours: shiroji (white), hi (red), sumi (black), yamabuki gold.
# Body colours come in three tones: 1 = bright core, 2 = mid, 3 = rim (shifted hue),
# which gives each fish a glossy, lit-from-above look.
PALETTE = {
    "w1": "#ffffff", "w2": "#fff1e4", "w3": "#ffbfa3",
    "r1": "#ff6a2b", "r2": "#ff2d1f", "r3": "#d4145a",
    "k1": "#2c2f4f", "k2": "#121225", "k3": "#5a5fc9",
    "g1": "#fff59a", "g2": "#ffcc1f", "g3": "#ff8a1a",
    "a1": "#a8c8ff", "a2": "#7f9fe4", "a3": "#5a6fd8",
    "G": "#ffffff", "e": "#0d0d14",
    # fins: see-through
    "fw": "#ffe3d6", "fr": "#ff7a4d", "fk": "#6a70ff", "fg": "#ffd23f", "fa": "#9fb7ff",
    "ft": "#ff8fb3",
    # pond
    "lp": "#23b26a", "lP": "#8af07a", "lv": "#c8ff5c", "fl": "#ff5fae", "fL": "#ffc2e2",
    "fy": "#ffe24a", "rp1": "#5fe8f5", "rp2": "#38a8ff", "rp3": "#a98bff", "pt": "#ff9ccf",
}
SEE_THROUGH = {"fw", "fr", "fk", "fg", "fa", "ft"}
TONED = {"w", "r", "k", "g", "a"}
FIN_OPACITY = 0.78


# ---- maths helpers ----------------------------------------------------------
def lerp(a, b, t):
    return a + (b - a) * t


def smooth_profile(points, x):
    """Piecewise lookup over [(x, y), ...] with smoothstep easing."""
    if x <= points[0][0]:
        return points[0][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            t = (x - x0) / (x1 - x0)
            t = t * t * (3 - 2 * t)
            return lerp(y0, y1, t)
    return points[-1][1]


# half-width of a koi seen from above, as a fraction of body length, along the body
BODY = [(0.0, 0.0), (0.025, 0.060), (0.08, 0.092), (0.22, 0.118), (0.36, 0.114),
        (0.55, 0.086), (0.72, 0.046), (0.80, 0.028)]


class Path2D:
    """A closed curve sampled densely and re-parametrised by arc length."""

    def __init__(self, fn, n=2400):
        pts = [fn(2 * math.pi * i / n) for i in range(n)]
        self.pts = pts
        self.cum = [0.0]
        for a, b in zip(pts, pts[1:] + pts[:1]):
            self.cum.append(self.cum[-1] + math.dist(a, b))
        self.length = self.cum[-1]

    def at(self, s):
        s %= self.length
        lo, hi = 0, len(self.cum) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if self.cum[mid] <= s:
                lo = mid
            else:
                hi = mid
        a = self.pts[lo % len(self.pts)]
        b = self.pts[(lo + 1) % len(self.pts)]
        seg = self.cum[lo + 1] - self.cum[lo]
        t = (s - self.cum[lo]) / seg if seg else 0
        return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))

    def tangent(self, s, h=2.0):
        a, b = self.at(s - h), self.at(s + h)
        d = math.dist(a, b) or 1
        return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)


class Koi:
    def __init__(self, path, length, beats, bursts, burst_phase, variety, seed):
        self.path, self.L, self.variety, self.seed = path, length, variety, seed
        n = self.n = 2000
        # Burst-and-coast envelope in [0, 1], `bursts` times per loop.
        env = []
        for i in range(n):
            u = (i / n * bursts - burst_phase) % 1.0
            env.append(math.exp(-((u - 0.12) / 0.09) ** 2) if u < 0.5 else 0.0)
        self.env = env
        # speed lags the tail beat (first-order lag), so the fish coasts after a burst
        v = 0.25
        for _ in range(3):  # repeat so the loop is periodic
            spd = []
            for e in env:
                v += (0.25 + 1.6 * e - v) * 0.006
                spd.append(v)
        tot, acc = sum(spd), 0.0
        self.dist = []
        for s_ in spd:
            self.dist.append(acc / tot * path.length)
            acc += s_
        # tail-beat phase: fast during bursts, slow lazy sweeps while coasting
        freq = [0.35 + 2.4 * e for e in env]
        tot, acc = sum(freq), 0.0
        self.phase = []
        for f in freq:
            self.phase.append(2 * math.pi * beats * acc / tot)
            acc += f

    def spine(self, tau, segs=26):
        i = int(tau * self.n) % self.n
        s_head, ph, burst = self.dist[i], self.phase[i], self.env[i]
        amp = self.L * (0.045 + 0.085 * burst)
        pts = []
        for j in range(segs + 1):
            sig = j / segs
            s = s_head - sig * self.L
            x, y = self.path.at(s)
            tx, ty = self.path.tangent(s)
            # travelling wave, amplitude rising steeply toward the tail
            off = amp * (0.04 + sig ** 2.3) * math.sin(ph - 2 * math.pi * sig / 0.95)
            pts.append((x - ty * off, y + tx * off))
        return pts, burst, ph


# ---- colour patterns, per variety ------------------------------------------
def blob(sig, v, cx, cv, rs, rv, wob=0.0, k=9.0):
    d = ((sig - cx) / rs) ** 2 + ((v - cv) / rv) ** 2
    return d < 1 + wob * math.sin(k * sig + 3 * v)


def body_colour(variety, sig, v, r, c, tau):
    """v in [-1, 1] across the body (0 = spine)."""
    if variety == "kohaku":      # white with red (hi) patches, red on the head
        hi = (blob(sig, v, 0.10, 0, 0.065, 0.9, 0.25)
              or blob(sig, v, 0.33, 0.1, 0.12, 0.95, 0.3, 14)
              or blob(sig, v, 0.58, -0.1, 0.09, 0.85, 0.3, 11))
        return "r" if hi else "w"
    if variety == "sanke":       # kohaku plus small sumi on the back, none on the head
        col = "r" if (blob(sig, v, 0.30, 0, 0.13, 0.9, 0.3, 12)
                      or blob(sig, v, 0.60, 0.15, 0.08, 0.8, 0.3)) else "w"
        if sig > 0.2 and abs(v) < 0.6 and (blob(sig, v, 0.42, 0.35, 0.035, 0.35)
                                            or blob(sig, v, 0.26, -0.3, 0.03, 0.3)
                                            or blob(sig, v, 0.68, -0.2, 0.03, 0.35)):
            col = "k"
        return col
    if variety == "showa":       # black base wrapping the body, red saddles, white windows, sumi on head
        if blob(sig, v, 0.05, 0, 0.05, 0.7):
            return "k"
        if blob(sig, v, 0.16, 0.1, 0.07, 0.9, 0.25) or blob(sig, v, 0.43, -0.15, 0.1, 0.8, 0.3):
            return "r"
        if blob(sig, v, 0.30, 0.6, 0.06, 0.5) or blob(sig, v, 0.62, 0.0, 0.06, 0.7, 0.2):
            return "w"
        return "k"
    if variety == "ogon":        # metallic gold: a sheen band sweeps down the body
        if math.sin(sig * 22 - tau * 2 * math.pi * 6 + v * 2.5) > 0.86:
            return "G"
        return "g"
    if variety == "asagi":       # blue-grey netted back, red cheeks and lower flanks, pale head
        if sig < 0.1:
            return "r" if abs(v) > 0.7 else "w"
        if abs(v) > 0.68:
            return "r"
        return "a"
    return "w"


FIN = {"kohaku": "fr", "sanke": "fw", "showa": "fk", "ogon": "fg", "asagi": "fr"}
TAIL = {"kohaku": "fw", "sanke": "fw", "showa": "fw", "ogon": "fg", "asagi": "fa"}


def shade(rr):
    """Character by distance from the spine (0 = centre, 1 = edge)."""
    if rr < 0.30:
        return "@"
    if rr < 0.55:
        return "#"
    if rr < 0.75:
        return "%"
    if rr < 0.90:
        return "*"
    return "+"


# ---- the pond ---------------------------------------------------------------
CX, CY = POND_W / 2, POND_H / 2


def make_koi():
    # wide, lazy loops across the pond; each koi does one lap per animation loop
    k1 = Path2D(lambda t: (CX + 300 * math.cos(t) + 28 * math.cos(3 * t),
                           CY + 92 * math.sin(t) - 10 * math.sin(2 * t)))
    k2 = Path2D(lambda t: (CX + 40 + 270 * math.sin(-t), CY + 78 * math.sin(-2 * t)))
    k3 = Path2D(lambda t: (CX - 150 + 175 * math.cos(-t) + 20 * math.cos(2 * t),
                           CY - 5 + 70 * math.sin(-t)))
    return [
        Koi(k1, 200, 18, 3, 0.00, "kohaku", 1),
        Koi(k2, 185, 17, 3, 0.40, "showa", 2),
        Koi(k3, 160, 14, 2, 0.70, "ogon", 3),
    ]


PADS = ((168, 7, 4.4, 2.4, True), (9, 28, 3.8, 0.7, True), (100, 31, 2.6, 4.2, False))  # col, row, radius, notch angle, lotus


def lily_pads():
    """Static pads (one with a lotus) drawn above the fish, so koi glide underneath."""
    cells = {}
    for (pc, pr, rad, notch, flower) in PADS:
        for r in range(ROWS):
            for c in range(COLS):
                dx, dy = (c - pc) * CW, (r - pr) * LH
                d = math.hypot(dx, dy) / (rad * LH)
                ang = math.atan2(dy, dx)
                if d < 1 and abs((ang - notch + math.pi) % (2 * math.pi) - math.pi) > 0.25:
                    vein = abs(math.sin(ang * 4)) < 0.18 and d > 0.2
                    cells[(r, c)] = ("%" if d > 0.85 else ("-" if vein else "#"),
                                     "lP" if d > 0.85 else ("lv" if vein else "lp"))
        if flower:
            for dc, dr, ch, cl in ((0, -2, "^", "fL"), (-2, -1, "(", "fl"), (2, -1, ")", "fl"),
                                   (-1, -1, "*", "fL"), (1, -1, "*", "fL"), (0, -1, "@", "fy"),
                                   (-3, 0, "<", "fl"), (3, 0, ">", "fl"), (-1, 0, "*", "fL"),
                                   (0, 0, "*", "fl"), (1, 0, "*", "fL"), (-2, 0, "*", "fl"),
                                   (2, 0, "*", "fl")):
                cells[(pr + dr, pc + dc - 3)] = (ch, cl)
    return cells


def ripples():
    """Sparse wavelets in three water colours."""
    grid = [[" "] * COLS for _ in range(ROWS)]
    cls = [[None] * COLS for _ in range(ROWS)]
    seed = 7
    for r in range(ROWS):
        for c in range(COLS):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            if seed % 47 == 0:
                grid[r][c] = "~" if seed % 3 else "-"
                cls[r][c] = ("rp1", "rp2", "rp3")[(seed >> 5) % 3]
    return grid, cls


def render_frame(kois, tau, pads):
    grid = [[" "] * COLS for _ in range(ROWS)]
    cls = [[None] * COLS for _ in range(ROWS)]
    for koi in kois:
        sp, burst, ph = koi.spine(tau)
        segs, L = len(sp) - 1, koi.L
        xs, ys = [q[0] for q in sp], [q[1] for q in sp]
        pad = L * 0.32
        c0, c1 = max(0, int((min(xs) - pad) / CW)), min(COLS - 1, int((max(xs) + pad) / CW) + 1)
        r0, r1 = max(0, int((min(ys) - pad) / LH)), min(ROWS - 1, int((max(ys) + pad) / LH) + 1)
        # fins flare while coasting (steering/braking), tuck in during a burst
        fin_len = L * (0.13 - 0.05 * burst) * (1 + 0.12 * math.sin(ph * 0.5 + koi.seed))
        for r in range(r0, r1 + 1):
            py = (r + 0.5) * LH
            for c in range(c0, c1 + 1):
                px = (c + 0.5) * CW
                best = None
                for j in range(segs):
                    ax, ay = sp[j]
                    bx, by = sp[j + 1]
                    dx, dy = bx - ax, by - ay
                    ll = dx * dx + dy * dy or 1e-9
                    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / ll))
                    qx, qy = ax + t * dx, ay + t * dy
                    d2 = (px - qx) ** 2 + (py - qy) ** 2
                    if best is None or d2 < best[0]:
                        cross = dx * (py - ay) - dy * (px - ax)
                        past_tip = j == segs - 1 and t >= 1.0
                        best = (d2, (j + t) / segs, 1 if cross >= 0 else -1, past_tip)
                d2, sig, side, past_tip = best
                if past_tip:
                    continue
                d = math.sqrt(d2)
                ch = cl = None
                hw = L * smooth_profile(BODY, sig)
                if sig <= 0.8 and d <= hw:
                    v = side * d / hw if hw else 0
                    ch = shade(d / hw)
                    cl = body_colour(koi.variety, sig, v, r, c, tau)
                    if cl in TONED:
                        rr = d / hw
                        cl += "1" if rr < 0.42 else ("2" if rr < 0.8 else "3")
                    if 0.045 < sig < 0.085 and 0.45 < d / hw < 0.95:
                        ch, cl = "o", ("w1" if cl.startswith("k") else "e")          # eyes
                    elif 0.3 < sig < 0.62 and d / hw < 0.18:
                        ch = "!" if koi.variety == "ogon" else "|"       # dorsal fin from above
                elif sig >= 0.76:
                    # caudal fin: a fan spreading behind the narrow peduncle, forked
                    u = (sig - 0.76) / 0.24
                    fw = L * (0.026 + 0.12 * u ** 0.85)
                    fork = u > 0.55 and d < L * 0.09 * ((u - 0.55) / 0.45) ** 1.3
                    if d <= fw and not fork:
                        ch = "~" if d / fw > 0.55 else ("=" if u < 0.4 else "%")
                        cl = "ft" if (u > 0.7 and koi.variety != "ogon") else TAIL[koi.variety]
                elif 0.14 < sig < 0.42 and d > hw:
                    # pectoral fins: swept back from just behind the head
                    out = d - hw
                    if out < fin_len:
                        uu = out / fin_len
                        if abs(sig - (0.19 + 0.13 * uu)) < 0.045 * (1 - 0.55 * uu):
                            ch = ":" if uu > 0.6 else ("/" if (side > 0) == (uu < 0.5) else "\\")
                            cl = FIN[koi.variety]
                elif 0.53 < sig < 0.59 and hw < d < hw + L * 0.05:
                    ch, cl = ",", FIN[koi.variety]                          # pelvic fins
                if ch:
                    grid[r][c], cls[r][c] = ch, cl
    for (r, c), (ch, cl) in pads.items():
        if 0 <= r < ROWS and 0 <= c < COLS:
            grid[r][c], cls[r][c] = ch, cl
    return grid, cls


def pads_svg(pads):
    """Pads are drawn once, above every frame, on a solid disc so fish vanish beneath them."""
    out = []
    for (pc, pr, rad, notch, _) in PADS:
        cx, cy, R = PX0 + (pc + 0.5) * CW, PY0 + (pr + 0.45) * LH, rad * LH + 1
        a0, a1 = notch - 0.25, notch + 0.25
        out.append(f'<path d="M{cx:.1f} {cy:.1f}L{cx + R * math.cos(a1):.1f} {cy + R * math.sin(a1):.1f}'
                   f'A{R:.1f} {R:.1f} 0 1 1 {cx + R * math.cos(a0):.1f} {cy + R * math.sin(a0):.1f}Z" fill="#12543a"/>')
    grid = [[" "] * COLS for _ in range(ROWS)]
    cls = [[None] * COLS for _ in range(ROWS)]
    for (r, c), (ch, cl) in pads.items():
        if 0 <= r < ROWS and 0 <= c < COLS:
            grid[r][c], cls[r][c] = ch, cl
    out.append(f'<g class="pond">{rows_svg(grid, cls, PX0, PY0)}</g>')
    return "".join(out)


def rows_svg(grid, cls, x0, y0):
    out = []
    for r in range(ROWS):
        if not any(cls[r]):
            continue
        last = max(i for i, v in enumerate(cls[r]) if v)
        parts, run, run_cls = [], "", "_"

        def flush():
            if run:
                parts.append(run if run_cls is None else f'<tspan class="{run_cls}">{escape(run)}</tspan>')

        for c in range(last + 1):
            k = cls[r][c]
            if k != run_cls:
                flush()
                run, run_cls = "", k
            run += grid[r][c] if k else " "
        flush()
        out.append(f'<text x="{x0}" y="{y0 + (r + 1) * LH - 2:.0f}">{"".join(parts)}</text>')
    return "".join(out)


# ---- card on the right ------------------------------------------------------
INFO_X = PX0
COMMANDS = [
    "python train.py --epochs 50 --lr 3e-4",
    "git commit -m \"it works on my machine\"",
    "claude \"why is the loss nan\"",
    "docker compose up --build",
    "pip install -r requirements.txt",
    "./feed-the-koi --gently",
]
CMD_DUR = 3.0 * len(COMMANDS)
INFO_LEFT = [
    ("Role", "ML engineer · builder"),
    ("Location", "Dar es Salaam, Tanzania"),
    ("Speaks", "English, Kiswahili"),
    ("Shell", "python, typescript, dart"),
]
INFO_RIGHT = [
    ("Interests", "deep learning, LLM agents, MCP"),
    ("Currently", "agents that know their limits"),
    ("Stack", "pytorch, fastapi, flutter"),
    ("Motto", "ship it, don't just score it"),
]


def build(still=None) -> str:
    kois = make_koi()
    pads = lily_pads()
    out = []
    p = out.append
    step = 100 / FRAMES
    css_cls = "".join(
        f".{k}{{fill:{v}{';opacity:%s' % FIN_OPACITY if k in SEE_THROUGH else ''}}}"
        for k, v in PALETTE.items())
    box = f'x="{PX0 - 6}" y="{PY0 - 6}" width="{POND_W + 12:.0f}" height="{POND_H + 12:.0f}"'
    p(f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" viewBox="0 0 {W} {H}" '
      f'width="{W}" height="{H}" role="img" '
      f'aria-label="Isaack Joshua: a terminal showing an ASCII koi pond and a profile card">')
    p(f"""<defs>
  <linearGradient id="pond" x1="0" y1="0" x2="0.5" y2="1">
    <stop offset="0" stop-color="#0f8f9c"/><stop offset="0.5" stop-color="#0b5f8f"/><stop offset="1" stop-color="#1d2a78"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.22" cy="0.15" r="0.6">
    <stop offset="0" stop-color="#8ff8ff" stop-opacity="0.35"/><stop offset="1" stop-color="#8ff8ff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="warm" cx="0.85" cy="0.95" r="0.55">
    <stop offset="0" stop-color="#ff5fae" stop-opacity="0.28"/><stop offset="1" stop-color="#ff5fae" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="rim" x1="0" x2="1"><stop offset="0" stop-color="#5fe8f5"/><stop offset="0.5" stop-color="#a98bff"/><stop offset="1" stop-color="#ff5fae"/></linearGradient>
  <linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="#ff2d1f"/><stop offset="0.35" stop-color="#ff8a1a"/><stop offset="0.7" stop-color="#ffcc1f"/><stop offset="1" stop-color="#ff5fae"/></linearGradient>
  <clipPath id="clip"><rect {box} rx="14"/></clipPath>
</defs>
<style>
  text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "DejaVu Sans Mono", "Liberation Mono", monospace; font-size: 13px; white-space: pre; }}
  .pond text {{ font-size: 8px; font-weight: 700; }}
  .f {{ opacity: 0; animation: f {DUR}s step-end infinite; }}
  @keyframes f {{ 0% {{ opacity: 1 }} {step:.4f}% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
  .m {{ opacity: 0; animation: m {CMD_DUR}s step-end infinite; }}
  @keyframes m {{ 0% {{ opacity: 1 }} {100 / len(COMMANDS):.4f}% {{ opacity: 0 }} 100% {{ opacity: 0 }} }}
  .c {{ animation: blink 1s step-end infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  .drift {{ animation: drift 7s ease-in-out infinite alternate; }}
  @keyframes drift {{ from {{ transform: translate(-5px, 0) }} to {{ transform: translate(5px, 2px) }} }}
  .ring {{ fill: none; stroke-width: 1.4; opacity: 0; transform-box: fill-box; transform-origin: center; animation: ring 6s ease-out infinite; }}
  @keyframes ring {{ 0% {{ opacity: .8; transform: scale(.2) }} 70% {{ opacity: 0; transform: scale(1.6) }} 100% {{ opacity: 0 }} }}
  .petal {{ font-size: 11px; font-weight: 700; animation: petal 26s linear infinite; }}
  @keyframes petal {{ 0% {{ transform: translate(0, 0) rotate(0deg) }} 25% {{ transform: translate({POND_W * 0.27:.0f}px, 14px) }} 50% {{ transform: translate({POND_W * 0.55:.0f}px, -6px) }} 75% {{ transform: translate({POND_W * 0.82:.0f}px, 12px) }} 100% {{ transform: translate({POND_W + 40:.0f}px, 0) }} }}
  .key {{ font-weight: 700 }} .val {{ fill: {FG} }} .dim {{ fill: {DIM} }}
  {css_cls}
</style>""")
    # window chrome
    p(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{BG}" stroke="#2f3549" stroke-width="2"/>')
    p(f'<path d="M1 13a12 12 0 0 1 12-12h{W - 26}a12 12 0 0 1 12 12v23H1z" fill="#16161e"/>')
    for i, col in enumerate((RED, YELLOW, GREEN)):
        p(f'<circle cx="{24 + i * 20}" cy="19" r="6" fill="{col}"/>')
    p(f'<text x="{W / 2}" y="24" text-anchor="middle" class="dim">isaack@dar-es-salaam: ~/pond</text>')
    p(f'<text x="{PX0}" y="{PY0 - 14}"><tspan fill="{GREEN}">➜</tspan><tspan fill="{CYAN}">  ~/pond </tspan>'
      f'<tspan class="val">./koi --swim</tspan></text>')

    # pond
    p('<g clip-path="url(#clip)">')
    p(f'<rect {box} fill="url(#pond)"/><rect {box} fill="url(#glow)"/><rect {box} fill="url(#warm)"/>')
    p('<g class="pond drift">')
    p(f'<g style="opacity:.6">{rows_svg(*ripples(), PX0, PY0)}</g>')
    p("</g>")
    for i, (rx, ry, rr) in enumerate(((140, 70, 26), (520, 220, 34), (330, 250, 22), (720, 90, 24), (600, 40, 18))):
        col = ("#5fe8f5", "#ff9ccf", "#a98bff", "#ffe24a", "#8af07a")[i % 5]
        p(f'<circle class="ring" cx="{PX0 + rx}" cy="{PY0 + ry}" r="{rr}" stroke="{col}" style="animation-delay:{i * 1.5}s"/>')
    p('<g class="pond">')
    for k in ([still] if still is not None else range(FRAMES)):
        grid, cls = render_frame(kois, k / FRAMES, {})
        body = rows_svg(grid, cls, PX0, PY0)
        if still is not None:
            p(f"<g>{body}</g>")
        else:
            p(f'<g class="f" style="animation-delay:{DUR * k / FRAMES:.3f}s">{body}</g>')
    p("</g>")
    p(pads_svg(pads))
    # sakura petals drifting across the surface, above everything
    for i, (py, ch, col, dl) in enumerate(((40, "*", "#ff9ccf", 0), (120, "o", "#ffc2e2", -7), (200, "*", "#ff5fae", -15),
                                          (260, "\'", "#ffd6ec", -20), (85, "*", "#ffe24a", -11))):
        p(f'<text class="petal" x="{PX0 - 30}" y="{PY0 + py}" fill="{col}" style="animation-delay:{dl}s">{escape(ch)}</text>')
    p("</g>")
    p(f'<rect {box} rx="14" fill="none" stroke="url(#rim)" stroke-width="2"/>')

    # card, under the pond
    y = PY0 + POND_H + 42
    p(f'<text x="{INFO_X}" y="{y}" font-weight="700" style="font-size:24px" fill="url(#t)">Isaack Joshua</text>')
    for i, col in enumerate(("#ff2d1f", "#ff8a1a", "#ffcc1f", "#8af07a", "#5fe8f5", "#38a8ff", "#a98bff", "#ff5fae")):
        p(f'<rect x="{W - 18 - 8 * 30 + i * 30 + 4}" y="{y - 14}" width="26" height="14" rx="2" fill="{col}"/>')
    y += 16
    p(f'<rect x="{INFO_X}" y="{y - 1}" width="{W - 18 - INFO_X}" height="2" rx="1" fill="url(#rim)"/>')
    key_cols = ("#ff6a2b", "#ffcc1f", "#8af07a", "#5fe8f5", "#ff5fae", "#a98bff", "#38a8ff", "#ff9ccf")
    for n, (col_x, items) in enumerate(((INFO_X, INFO_LEFT), (INFO_X + 400, INFO_RIGHT))):
        yy = y
        for i, (key, val) in enumerate(items):
            yy += 25
            p(f'<text x="{col_x}" y="{yy}"><tspan class="key" fill="{key_cols[n * 4 + i]}">{escape(key + ":"):<11}</tspan>'
              f'<tspan class="val">{escape(val)}</tspan></text>')
    y += 25 * 4 + 36
    p(f'<text x="{INFO_X}" y="{y}"><tspan fill="{GREEN}">➜</tspan><tspan fill="{CYAN}">  ~ </tspan></text>')
    for i, cmd in enumerate(COMMANDS):
        p(f'<g class="m" style="animation-delay:{i * CMD_DUR / len(COMMANDS):.2f}s">'
          f'<text x="{INFO_X + 40}" y="{y}" class="val">{escape(cmd)}</text>'
          f'<rect class="c" x="{INFO_X + 40 + len(cmd) * 7.83 + 3:.1f}" y="{y - 12}" width="8" height="16" fill="{FG}"/></g>')
    p("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--still":
        Path(sys.argv[3]).write_text(build(still=int(sys.argv[2])), encoding="utf-8")
        print(sys.argv[3])
    else:
        OUT.write_text(build(), encoding="utf-8")
        print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB, {FRAMES} frames)")
