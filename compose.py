#!/usr/bin/env python3
"""Compose the 6 December 2026 front page for the make.fun news-image bounty.

Original vector-style illustration + typography drawn with PIL; no photos.
Every headline traces to a verified report listed in build-notes.md.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (22, 22, 24)
RED = (168, 38, 28)
NAVY = (27, 48, 80)
GOLD = (176, 132, 46)
MUTED = (92, 88, 80)
RULE = (60, 58, 54)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def centered(draw, cx, y, s, f, fill=INK):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tracked(draw, x, y, s, f, fill, track=3):
    """Letterspaced small-caps style text; returns end x."""
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill)
        x += text_w(draw, ch, f) + track
    return x - track


def tracked_w(draw, s, f, track=3):
    return sum(text_w(draw, ch, f) + track for ch in s) - track


# ---------------------------------------------------------------- glyphs
def glyph_skyline(d, x, y, w, h):
    """Night skyline with missile arcs and a dam, for the lead story."""
    # draw on its own layer so arcs clip at the panel edge
    layer = Image.new("RGB", (w, h), (16, 24, 44))
    ld = ImageDraw.Draw(layer)
    for sx, sy in [(30, 14), (110, 30), (190, 10), (280, 26), (380, 14),
                   (470, 32), (560, 12), (650, 24), (740, 16), (840, 28),
                   (70, 44), (330, 42), (700, 44), (900, 12)]:
        ld.ellipse([sx, sy, sx + 3, sy + 3], fill=(210, 214, 226))

    def arc(x0, y0, x1, y1, lift, col, wd=3):
        pts = []
        for i in range(41):
            t = i / 40
            pts.append((x0 + (x1 - x0) * t,
                        y0 + (y1 - y0) * t - lift * math.sin(math.pi * t)))
        ld.line(pts, fill=col, width=wd)
        ld.ellipse([x1 - 5, y1 - 5, x1 + 5, y1 + 5], fill=col)

    base = h
    arc(30, 26, 330, base - 56, 42, (232, 110, 52))
    arc(150, 12, 480, base - 48, 52, (232, 110, 52))
    arc(560, 20, 270, base - 66, 38, (232, 110, 52))
    arc(760, 14, 620, base - 52, 44, (232, 110, 52))
    arc(250, base - 54, 360, 52, 22, (190, 206, 232), 2)
    arc(440, base - 46, 500, 36, 18, (190, 206, 232), 2)
    ld.ellipse([318, base - 68, 342, base - 44], fill=(246, 176, 84))
    ld.ellipse([326, base - 60, 334, base - 52], fill=(255, 226, 160))
    # buildings across the full width
    heights = [58, 84, 46, 96, 66, 80, 52, 90, 62, 74, 48, 86, 56, 70, 44, 78]
    bx = 6
    for i, bh in enumerate(heights):
        bw = 46 if i % 2 else 58
        if bx + bw > w - 130:
            break
        ld.rectangle([bx, base - bh, bx + bw, base], fill=(8, 12, 24))
        for wy in range(base - bh + 7, base - 7, 13):
            for wx in range(bx + 6, bx + bw - 6, 12):
                if (wx * 7 + wy * 3) % 5 in (0, 2):
                    ld.rectangle([wx, wy, wx + 4, wy + 6], fill=(244, 200, 110))
        bx += bw + 7
    # church dome at right
    dx = w - 116
    ld.rectangle([dx, base - 52, dx + 54, base], fill=(8, 12, 24))
    ld.pieslice([dx + 3, base - 84, dx + 51, base - 40], 180, 360, fill=(8, 12, 24))
    ld.line([dx + 27, base - 84, dx + 27, base - 96], fill=(8, 12, 24), width=3)
    ld.ellipse([dx + 24, base - 102, dx + 30, base - 96], fill=(244, 200, 110))
    # dam arc foreground right
    ld.arc([w - 240, base - 34, w - 8, base + 34], 180, 325,
           fill=(130, 152, 184), width=5)
    d._image.paste(layer, (x, y))


def glyph_jet(d, x, y, w, h):
    """Jet over a strait map blob."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    # sea
    d.polygon([(x, y + h), (x + w * 0.42, y + h), (x + w * 0.62, y + h * 0.55),
               (x + w, y + h * 0.62), (x + w, y + h)], fill=(96, 138, 178))
    # land masses
    d.polygon([(x, y), (x + w * 0.5, y), (x + w * 0.62, y + h * 0.55),
               (x + w * 0.42, y + h), (x, y + h)], fill=(216, 198, 158))
    d.polygon([(x + w * 0.66, y), (x + w, y), (x + w, y + h * 0.62),
               (x + w * 0.62, y + h * 0.55)], fill=(216, 198, 158))
    # jet silhouette (top-down F-16: nose right, delta wings, tail fins)
    cx, cy = x + w * 0.50, y + h * 0.36
    jet = [(cx + 62, cy), (cx + 34, cy - 6), (cx + 8, cy - 7), (cx - 6, cy - 26),
           (cx - 20, cy - 26), (cx - 14, cy - 8), (cx - 34, cy - 9),
           (cx - 44, cy - 20), (cx - 52, cy - 20), (cx - 46, cy - 4),
           (cx - 52, cy), (cx - 46, cy + 4), (cx - 52, cy + 20),
           (cx - 44, cy + 20), (cx - 34, cy + 9), (cx - 14, cy + 8),
           (cx - 20, cy + 26), (cx - 6, cy + 26), (cx + 8, cy + 7),
           (cx + 34, cy + 6)]
    d.polygon(jet, fill=(40, 48, 62))
    d.ellipse([cx + 26, cy - 3, cx + 42, cy + 3], fill=(140, 170, 200))
    d.line([cx - 52, cy, cx - 92, cy + 4], fill=(120, 128, 140), width=3)
    # rescue boat
    bx, by = x + w * 0.72, y + h * 0.82
    d.polygon([(bx - 22, by), (bx + 22, by), (bx + 14, by + 9), (bx - 14, by + 9)],
              fill=(168, 38, 28))
    d.rectangle([bx - 6, by - 8, bx + 8, by], fill=(240, 240, 240))
    d.arc([bx - 30, by + 8, bx + 30, by + 20], 0, 180, fill=(70, 110, 150), width=2)


def glyph_star(d, x, y, w, h):
    """US star + bars, stark."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 56))
    for i in range(3):
        yy = y + 14 + i * 22
        d.rectangle([x + 14, yy, x + w - 14, yy + 10], fill=(168, 38, 28))
    cx, cy, r = x + w / 2, y + h * 0.60, min(w, h) * 0.32
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(240, 238, 230))


def glyph_satellite(d, x, y, w, h):
    """Satellite firing at a rising missile, Earth limb below."""
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 30))
    for sx, sy in [(20, 14), (70, 30), (150, 10), (240, 26), (300, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(210, 214, 226))
    # earth limb
    d.pieslice([x - w * 0.3, y + h * 0.72, x + w * 1.3, y + h * 2.1], 180, 360,
               fill=(46, 92, 150))
    d.arc([x - w * 0.3, y + h * 0.72, x + w * 1.3, y + h * 2.1], 180, 360,
          fill=(120, 180, 230), width=3)
    # satellite
    sx, sy = x + w * 0.36, y + h * 0.32
    d.rectangle([sx - 15, sy - 11, sx + 15, sy + 11], fill=(200, 206, 216))
    d.rectangle([sx - 58, sy - 6, sx - 19, sy + 6], fill=(70, 110, 180))
    d.rectangle([sx + 19, sy - 6, sx + 58, sy + 6], fill=(70, 110, 180))
    # missile rising from earth
    mx, my = x + w * 0.76, y + h * 0.70
    d.polygon([(mx, my - 34), (mx + 9, my), (mx - 9, my)], fill=(230, 230, 230))
    d.polygon([(mx - 4, my + 2), (mx + 4, my + 2), (mx, my + 16)], fill=(246, 176, 84))
    # projectile line satellite -> missile
    d.line([sx + 10, sy + 6, mx - 6, my - 18], fill=(246, 120, 80), width=3)
    d.ellipse([mx - 14, my - 28, mx - 4, my - 18], fill=(246, 176, 84))


def glyph_mine(d, x, y, w, h):
    """Desert mountains + mine headframe."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 224, 196))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.30), (x + w * 0.55, y + h)],
              fill=(150, 112, 78))
    d.polygon([(x + w * 0.40, y + h), (x + w * 0.72, y + h * 0.22), (x + w, y + h)],
              fill=(128, 94, 64))
    # terraced pit lines
    for i in range(3):
        yy = y + h * (0.55 + i * 0.13)
        d.line([x + w * 0.52, yy, x + w * 0.94, yy], fill=(104, 76, 50), width=3)
    # headframe
    hx = x + w * 0.18
    d.line([hx, y + h * 0.86, hx + 16, y + h * 0.52], fill=(60, 48, 36), width=4)
    d.line([hx + 32, y + h * 0.86, hx + 16, y + h * 0.52], fill=(60, 48, 36), width=4)
    d.line([hx + 6, y + h * 0.68, hx + 26, y + h * 0.68], fill=(60, 48, 36), width=3)
    d.ellipse([hx + 11, y + h * 0.48, hx + 21, y + h * 0.58], outline=(60, 48, 36), width=3)
    d.line([hx + 16, y + h * 0.58, hx + 16, y + h * 0.80], fill=(60, 48, 36), width=2)
    d.rectangle([hx + 11, y + h * 0.78, hx + 21, y + h * 0.88], outline=(60, 48, 36), width=2)


def glyph_marbles(d, x, y, w, h):
    """Marble voting: drums and marbles."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 228))
    for i, col in enumerate([(168, 38, 28), (27, 48, 80), (176, 132, 46)]):
        cx = x + w * (0.22 + i * 0.28)
        top = y + h * 0.42
        d.rectangle([cx - 26, top, cx + 26, y + h * 0.9], fill=col)
        d.ellipse([cx - 26, top - 8, cx + 26, top + 8], fill=(240, 240, 240),
                  outline=(90, 90, 90))
        d.ellipse([cx - 7, top - 4, cx + 7, top + 4], fill=(30, 30, 30))
    for mx, my in [(0.18, 0.20), (0.38, 0.12), (0.58, 0.22), (0.80, 0.14)]:
        px, py = x + w * mx, y + h * my
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(90, 160, 90),
                  outline=(50, 90, 50))
        d.ellipse([px - 4, py - 5, px + 1, py], fill=(210, 240, 210))


def glyph_island(d, x, y, w, h):
    """Papua-shaped island blob with markers."""
    d.rectangle([x, y, x + w, y + h], fill=(224, 234, 238))
    pts = [(0.06, 0.40), (0.16, 0.24), (0.26, 0.34), (0.34, 0.18), (0.48, 0.28),
           (0.62, 0.20), (0.78, 0.30), (0.94, 0.24), (0.90, 0.48), (0.74, 0.58),
           (0.58, 0.52), (0.44, 0.62), (0.30, 0.56), (0.16, 0.64), (0.08, 0.52)]
    d.polygon([(x + w * px, y + h * py) for px, py in pts], fill=(96, 140, 96))
    for px, py in [(0.30, 0.42), (0.55, 0.38), (0.76, 0.40)]:
        cx, cy = x + w * px, y + h * py
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(168, 38, 28))
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255))
    d.text((x + 10, y + h - 24), "PAPUA", font=font(SANS_B, 15), fill=(40, 70, 40))


def glyph_chip(d, x, y, w, h):
    """Chip with falling chart."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 240))
    cx, cy = x + w * 0.34, y + h * 0.52
    s = min(w, h) * 0.30
    for i in range(-2, 3):
        off = i * s * 0.42
        d.line([cx + off, cy - s - 14, cx + off, cy - s], fill=(90, 90, 96), width=4)
        d.line([cx + off, cy + s, cx + off, cy + s + 14], fill=(90, 90, 96), width=4)
        d.line([cx - s - 14, cy + off, cx - s, cy + off], fill=(90, 90, 96), width=4)
        d.line([cx + s, cy + off, cx + s + 14, cy + off], fill=(90, 90, 96), width=4)
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(30, 34, 44))
    d.rectangle([cx - s * 0.45, cy - s * 0.45, cx + s * 0.45, cy + s * 0.45],
                outline=(120, 200, 140), width=3)
    # falling line
    pts = [(x + w * 0.62, y + h * 0.24), (x + w * 0.72, y + h * 0.38),
           (x + w * 0.80, y + h * 0.34), (x + w * 0.90, y + h * 0.62),
           (x + w * 0.97, y + h * 0.78)]
    d.line(pts, fill=(168, 38, 28), width=4)
    d.polygon([(x + w * 0.97, y + h * 0.86), (x + w * 0.92, y + h * 0.74),
               (x + w * 1.0, y + h * 0.74)], fill=(168, 38, 28))


def glyph_ball(d, x, y, w, h):
    """Football + F1 flag strip."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 240, 226))
    cx, cy, r = x + w * 0.30, y + h * 0.52, min(w, h) * 0.32
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 250),
              outline=(60, 60, 60), width=2)
    pts = []
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        pts.append((cx + r * 0.42 * math.cos(ang), cy + r * 0.42 * math.sin(ang)))
    d.polygon(pts, fill=(40, 40, 44))
    for px, py in pts:
        d.line([px, py, cx + (px - cx) * 2.2, cy + (py - cy) * 2.2],
               fill=(60, 60, 60), width=2)
    # chequered flag
    fx, fy = x + w * 0.58, y + h * 0.22
    d.line([fx, fy, fx, fy + h * 0.62], fill=(60, 60, 60), width=4)
    cell = 11
    for r_i in range(4):
        for c_i in range(6):
            col = (30, 30, 30) if (r_i + c_i) % 2 == 0 else (250, 250, 250)
            d.rectangle([fx + 2 + c_i * cell, fy + r_i * cell,
                         fx + 2 + (c_i + 1) * cell, fy + (r_i + 1) * cell],
                        fill=col, outline=(120, 120, 120))


# ---------------------------------------------------------------- layout
def panel(d, x, y, w, kicker, headline, deck, glyph, glyph_h=70):
    """One secondary story panel. Returns bottom y."""
    kf = font(SANS_B, 14)
    tracked(d, x, y, kicker, kf, RED, track=2)
    y += 20
    hf = font(SERIF_B, 23)
    for line in wrap(d, headline, hf, w):
        d.text((x, y), line, font=hf, fill=INK)
        y += 26
    y += 1
    df = font(SANS, 14)
    for line in wrap(d, deck, df, w):
        d.text((x, y), line, font=df, fill=(52, 50, 46))
        y += 18
    y += 5
    glyph(d, x, y, w, glyph_h)
    return y + glyph_h


def wide_panel(d, x, y, w, kicker, headline, deck, glyph):
    """Bottom-strip panel: glyph left, text right. Returns bottom y."""
    gw = 150
    glyph(d, x, y, gw, 96)
    tx = x + gw + 16
    tw = w - gw - 16
    kf = font(SANS_B, 14)
    tracked(d, tx, y, kicker, kf, RED, track=2)
    ty = y + 20
    hf = font(SERIF_B, 24)
    for line in wrap(d, headline, hf, tw):
        d.text((tx, ty), line, font=hf, fill=INK)
        ty += 27
    ty += 1
    df = font(SANS, 14)
    for line in wrap(d, deck, df, tw):
        d.text((tx, ty), line, font=df, fill=(52, 50, 46))
        ty += 18
    return max(y + 96, ty)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34
    CW = W - 2 * M

    # ---------------- masthead
    d.line([M, 26, W - M, 26], fill=RULE, width=3)
    d.line([M, 32, W - M, 32], fill=RULE, width=1)
    centered(d, W / 2, 38, "THE WORLD", font(SERIF_B, 78))
    sub = "SUNDAY 6 DECEMBER 2026"
    sf = font(SANS_B, 20)
    sw = tracked_w(d, sub, sf, track=4)
    tracked(d, (W - sw) / 2, 122, sub, sf, INK, track=4)
    centered(d, W / 2, 148, "The day's world news, in one page",
             font(SERIF_I, 18), fill=MUTED)
    d.line([M, 176, W - M, 176], fill=RULE, width=1)
    d.line([M, 181, W - M, 181], fill=RULE, width=3)

    # ---------------- lead story
    y = 194
    kf = font(SANS_B, 16)
    tracked(d, M, y, "UKRAINE · WAR IN EUROPE", kf, RED, track=2)
    y += 24
    d.text((M, y), "Missiles pound Kyiv", font=font(SERIF_B, 66), fill=INK)
    y += 76
    deck = ("Russia launches 123 drones and 25 cruise missiles — homes and "
            "the Kaniv dam are hit, at least 12 dead in the weekend's strikes.")
    df = font(SERIF, 19)
    for line in wrap(d, deck, df, CW):
        d.text((M, y), line, font=df, fill=(40, 38, 34))
        y += 25
    y += 6
    glyph_skyline(d, M, y, CW, 96)
    y += 96 + 10
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 10

    # ---------------- row 1
    col_w = (CW - 2 * 26) // 3
    xs = [M, M + col_w + 26, M + 2 * (col_w + 26)]
    bottoms = []
    bottoms.append(panel(
        d, xs[0], y, col_w, "THE GULF",
        "F-16 down near Hormuz",
        "Pilot rescued by a drone boat; US probes friendly fire.",
        glyph_jet))
    bottoms.append(panel(
        d, xs[1], y, col_w, "UNITED STATES",
        "First military execution since 1961",
        "Fort Hood gunman Nidal Hasan faces a firing squad.",
        glyph_star))
    bottoms.append(panel(
        d, xs[2], y, col_w, "SPACE",
        "A weapon fired from orbit",
        "China's satellite test is “brazen”, a US admiral warns.",
        glyph_satellite))
    for vx in (xs[1] - 13, xs[2] - 13):
        d.line([vx, y, vx, max(bottoms)], fill=(190, 184, 170), width=1)
    y = max(bottoms) + 10
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 10

    # ---------------- row 2
    bottoms = []
    bottoms.append(panel(
        d, xs[0], y, col_w, "PAKISTAN",
        "Mine siege ends, 8 hostages dead",
        "Militants seized the Reko Diq copper mine; 950 evacuated.",
        glyph_mine))
    bottoms.append(panel(
        d, xs[1], y, col_w, "THE GAMBIA",
        "Barrow leads the marble count",
        "Early results put the president ahead for a third term.",
        glyph_marbles))
    bottoms.append(panel(
        d, xs[2], y, col_w, "PAPUA",
        "64 dead, 11,000 flee unrest",
        "Indonesia orders an inquiry; curfews grip Papua's towns.",
        glyph_island))
    for vx in (xs[1] - 13, xs[2] - 13):
        d.line([vx, y, vx, max(bottoms)], fill=(190, 184, 170), width=1)
    y = max(bottoms) + 10
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 10

    # ---------------- bottom strip
    half = (CW - 26) // 2
    b1 = wide_panel(d, M, y, half, "MARKETS",
                    "Nvidia delays its results",
                    "Chip giant admits “material weaknesses” in controls; "
                    "shares slide 8%.",
                    glyph_chip)
    b2 = wide_panel(d, M + half + 26, y, half, "SPORT",
                    "Verstappen wins Abu Dhabi",
                    "Passes Piastri on the penultimate lap for Red "
                    "Bull; champion Antonelli third. Ireland women "
                    "beat Poland 2–0 for Brazil 2027.",
                    glyph_ball)
    d.line([M + half + 13, y, M + half + 13, max(b1, b2)],
           fill=(190, 184, 170), width=1)
    y = max(b1, b2) + 10
    d.line([M, y, W - M, y], fill=RULE, width=3)
    y += 9
    centered(d, W / 2, y, "THE WORLD — Sunday 6 December 2026",
             font(SANS_B, 13), fill=MUTED)
    assert y + 20 <= H, f"overflow: footer at {y}"

    here = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(here, "assets")
    out = os.path.join(assets if os.path.isdir(assets) else here, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out), "bytes; footer y =", y)


if __name__ == "__main__":
    main()
