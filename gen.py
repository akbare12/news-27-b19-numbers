#!/usr/bin/env python3
"""news-27-b19-numbers: Friday 27 November 2026 front page (PIL, build-time only).

Renders entry.png: newspaper front page, 36 stories, 6 regions.
Trio B heroes (left to right): NZ 65-65, EU summit no deal, 155 drones.
Numbers strip: 155 DRONES / 110 DOWNED / 27 LOCATIONS / EU45BN / 65-65 / $97.71.
No UTC strip (only one verified time exists in the canon).
Map: dotted tan continents, numbered pins. DATE CHECK: red-border box.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (255, 252, 244)
NAVY = (27, 42, 74)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
GOLD_D = (150, 115, 20)
INK = (32, 30, 26)
MUTED = (96, 89, 74)
TAN = (217, 196, 154)
TAN_D = (178, 150, 96)
TEAL = (47, 93, 80)
GREEN = (34, 120, 70)
BROWN = (138, 90, 43)
SLATE = (90, 106, 130)
DARK = (18, 24, 40)
SKY = (186, 205, 222)
SEA = (64, 112, 142)
LINE = (198, 186, 158)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font("DejaVuSerif.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def wrap(text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(d, cx, y, s, fnt, fill=INK):
    d.text((cx - fnt.getlength(s) / 2, y), s, font=fnt, fill=fill)


BADGE_FILL = {"O": NAVY, "C": GREEN, "R": GOLD_D, "CL": RED}


def badge(d, x, y, letter, size=13):
    w = 20 if letter == "CL" else 14
    d.rectangle([x, y, x + w, y + size], fill=BADGE_FILL[letter])
    f = sans_b(9 if letter == "CL" else 10)
    d.text((x + (w - f.getlength(letter)) / 2, y + 1), letter,
           font=f, fill=(255, 255, 255))
    return w


def star(d, cx, cy, r, fill):
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def poly_star_burst(d, cx, cy, r1, r2, n, fill):
    import math
    pts = []
    for i in range(n * 2):
        ang = i * math.pi / n
        rr = r1 if i % 2 == 0 else r2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


# ---------------- scenes (drawn illustrations, no photos) ----------------

def scene_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 216, 228))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 140, 110))
    # Beehive (Wellington parliament) silhouette
    bx, bw = x + w * 0.36, w * 0.28
    d.rectangle([bx, y + 22, bx + bw, y + h - 26], fill=NAVY)
    d.pieslice([bx - 4, y + 6, bx + bw + 4, y + 30], 180, 360, fill=NAVY)
    d.rectangle([bx + bw * 0.45, y + 2, bx + bw * 0.55, y + 8], fill=GOLD)
    for i in range(4):
        yy = y + 30 + i * 12
        d.rectangle([bx + 6, yy, bx + bw - 6, yy + 5], fill=(120, 140, 170))
    # two bars 65 vs 65
    d.rectangle([x + 8, y + h - 58, x + 34, y + h - 26], fill=RED)
    d.rectangle([x + w - 34, y + h - 58, x + w - 8, y + h - 26], fill=NAVY)
    f = sans_b(13)
    center(d, x + 21, y + h - 52, "65", f, (255, 255, 255))
    center(d, x + w - 21, y + h - 52, "65", f, (255, 255, 255))
    d.text((x + 8, y + 4), "WELLINGTON", font=sans_b(9), fill=NAVY)


def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy, r = x + w / 2, y + h / 2 - 6, 34
    import math
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(d, cx + r * math.cos(ang), cy + r * math.sin(ang), 6, GOLD)
    d.line([(cx - 6, cy - 40), (cx + 10, cy - 12), (cx - 8, cy + 8),
            (cx + 12, cy + 30), (cx - 2, cy + 44)], fill=RED, width=3)
    d.ellipse([x + 18, y + h - 22, x + w - 18, y + h - 6], fill=TAN)
    d.text((x + 8, y + 4), "BRUSSELS", font=sans_b(9), fill=(255, 255, 255))


def scene_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DARK)
    import random
    rnd = random.Random(7)
    for _ in range(26):
        sx, sy = x + rnd.randint(4, w - 4), y + rnd.randint(4, h - 30)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # drones: body + rotor arms
    for dx, dy, s in [(x + 60, y + 26, 9), (x + 150, y + 16, 11),
                      (x + 240, y + 34, 8), (x + 200, y + 52, 7)]:
        d.rectangle([dx - s, dy - 3, dx + s, dy + 3], fill=(200, 200, 190))
        d.line([(dx - s - 5, dy - 5), (dx + s + 5, dy - 5)], fill=(200, 200, 190), width=2)
        d.line([(dx - s - 5, dy + 5), (dx + s + 5, dy + 5)], fill=(200, 200, 190), width=2)
        d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=RED)
    # explosions
    poly_star_burst(d, x + 110, y + h - 30, 16, 7, 8, (255, 170, 40))
    poly_star_burst(d, x + 260, y + h - 24, 12, 5, 8, (255, 120, 30))
    # skyline
    for bx, bw, bh in [(0, 40, 18), (44, 30, 26), (78, 46, 14),
                       (128, 34, 22), (166, 40, 16), (210, 36, 24),
                       (250, 42, 15), (292, 36, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(10, 14, 26))
        for wy in range(y + h - bh + 4, y + h - 4, 7):
            d.rectangle([x + bx + 5, wy, x + bx + 9, wy + 3], fill=(255, 210, 90))
    d.text((x + 8, y + 4), "KYIV — NIGHT", font=sans_b(9), fill=(255, 255, 255))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 34, y + 5, x + w - 12, y + 27], fill=(255, 200, 90))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=SEA)
    d.rectangle([x + 22, y + h - 30, x + w - 22, y + h - 16], fill=(40, 40, 48))
    d.rectangle([x + w - 52, y + h - 42, x + w - 30, y + h - 30], fill=(40, 40, 48))
    d.line([(x + 4, y + h - 10), (x + w - 4, y + h - 10)], fill=(255, 255, 255), width=2)


def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 198, 148))
    for tx, tw, th in [(14, 12, 34), (32, 10, 26), (110, 12, 36), (128, 10, 28)]:
        d.rectangle([x + tx, y + h - th, x + tx + tw, y + h], fill=(70, 60, 55))
    d.rectangle([x + 52, y + h - 22, x + 108, y + h], fill=(90, 80, 72))
    for fx, fy, s in [(70, y + h - 30, 12), (92, y + h - 26, 9)]:
        poly_star_burst(d, fx, fy, s, s * 0.45, 6, (255, 140, 30))
        poly_star_burst(d, fx, fy, s * 0.55, s * 0.25, 6, (255, 220, 80))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 190, 178))
    for bx, bw, bh in [(8, 34, 30), (46, 28, 40), (78, 36, 26), (118, 30, 34)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(110, 102, 92))
        for wy in range(y + h - bh + 5, y + h - 4, 8):
            d.rectangle([x + bx + 5, wy, x + bx + 10, wy + 4], fill=(60, 55, 48))
    d.ellipse([x + 60, y + 2, x + 84, y + 20], fill=(150, 144, 134))
    d.ellipse([x + 96, y + 8, x + 114, y + 22], fill=(160, 154, 144))


def scene_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER)
    bars = [10, 16, 14, 22, 30, 38]
    for i, bh in enumerate(bars):
        bx = x + 14 + i * 24
        d.rectangle([bx, y + h - 6 - bh, bx + 16, y + h - 6], fill=GREEN)
    d.line([(x + 10, y + h - 14), (x + w - 12, y + 8)], fill=RED, width=3)
    d.polygon([(x + w - 12, y + 8), (x + w - 26, y + 8), (x + w - 14, y + 20)],
              fill=RED)


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 96, 110))
    d.ellipse([x + 16, y + 6, x + 70, y + 26], fill=(60, 64, 78))
    d.ellipse([x + 60, y + 2, x + 120, y + 24], fill=(70, 74, 88))
    d.ellipse([x + 110, y + 8, x + 150, y + 26], fill=(60, 64, 78))
    d.polygon([(x + 84, y + 24), (x + 70, y + 44), (x + 82, y + 44),
               (x + 72, y + h - 4), (x + 92, y + 40), (x + 80, y + 40),
               (x + 94, y + 24)], fill=(255, 220, 60))
    for rx in (30, 50, 120, 140):
        d.line([(x + rx, y + 32), (x + rx - 3, y + 44)], fill=(180, 190, 210), width=2)


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 60))
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 22, cy - 16, cx + 22, cy + 16], fill=GOLD)
    d.rectangle([cx - 14, cy - 9, cx + 14, cy + 9], fill=NAVY)
    for px in range(cx - 18, cx + 19, 9):
        d.line([(px, cy - 22), (px, cy - 16)], fill=GOLD, width=2)
        d.line([(px, cy + 16), (px, cy + 22)], fill=GOLD, width=2)
    center(d, cx, cy - 7, "AI", sans_b(13), (255, 255, 255))


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 240, 225))
    import math
    for cx, cy, r in [(x + 40, y + 26, 12), (x + 90, y + 20, 9),
                      (x + 125, y + 32, 11), (x + 65, y + 38, 7)]:
        for i in range(8):
            ang = i * math.pi / 4
            d.line([(cx + r * math.cos(ang), cy + r * math.sin(ang)),
                    (cx + (r + 5) * math.cos(ang), cy + (r + 5) * math.sin(ang))],
                   fill=RED, width=2)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)


def scene_mecca(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    cols = [GREEN, RED, TEAL]
    for i, c in enumerate(cols):
        px = x + 30 + i * 52
        d.line([(px, y + 6), (px, y + h - 4)], fill=(80, 70, 55), width=2)
        d.polygon([(px, y + 6), (px + 30, y + 12), (px, y + 20)], fill=c)
    d.ellipse([x + w - 46, y + h - 20, x + w - 16, y + h - 4], fill=GOLD_D)
    d.rectangle([x + w - 52, y + h - 8, x + w - 10, y + h - 4], fill=GOLD_D)


def scene_latvia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 52, 38))
    cx, cy = x + 40, y + h - 8
    for r in (18, 30, 42):
        d.arc([cx - r, cy - r, cx + r, cy + r], 270, 360, fill=(120, 220, 140), width=2)
    d.ellipse([x + 108, y + 12, x + 114, y + 18], fill=(255, 80, 60))
    d.polygon([(x + 120, y + 30), (x + 140, y + 26), (x + 132, y + 38)], fill=(220, 220, 210))
    d.polygon([(x + 96, y + 40), (x + 116, y + 36), (x + 108, y + 48)], fill=(200, 200, 190))


def scene_factory(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 205, 192))
    d.rectangle([x + 12, y + h - 26, x + 100, y + h], fill=(96, 90, 84))
    d.rectangle([x + 112, y + h - 40, x + 122, y + h], fill=(80, 74, 68))
    d.polygon([(x + 12, y + h - 26), (x + 30, y + h - 38), (x + 48, y + h - 26)],
              fill=(120, 114, 106))
    poly_star_burst(d, x + 132, y + 16, 13, 6, 8, (255, 140, 30))
    d.ellipse([x + 104, y + 2, x + 122, y + 14], fill=(150, 144, 134))


def scene_power(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 56, 72))
    px = x + w // 2
    d.line([(px, y + 6), (px, y + h - 4)], fill=(180, 180, 170), width=3)
    d.line([(px - 22, y + 14), (px + 22, y + 14)], fill=(180, 180, 170), width=2)
    d.line([(px - 16, y + 24), (px + 16, y + 24)], fill=(180, 180, 170), width=2)
    d.line([(x + 8, y + 10), (px - 22, y + 14)], fill=(140, 140, 130), width=1)
    d.line([(px + 22, y + 14), (x + w - 8, y + 10)], fill=(140, 140, 130), width=1)
    d.polygon([(px + 30, y + 12), (px + 20, y + 30), (px + 28, y + 30),
               (px + 18, y + h - 6), (px + 34, y + 26), (px + 26, y + 26),
               (px + 36, y + 12)], fill=(255, 220, 60))


def scene_boats(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 18, x + w, y + h], fill=SEA)
    for bx, bw in [(18, 44), (86, 52)]:
        d.polygon([(x + bx, y + h - 18), (x + bx + bw, y + h - 18),
                   (x + bx + bw - 8, y + h - 8), (x + bx + 8, y + h - 8)],
                  fill=(120, 70, 40))
        d.line([(x + bx + bw // 2, y + h - 18), (x + bx + bw // 2, y + h - 32)],
               fill=(80, 60, 40), width=2)
        d.polygon([(x + bx + bw // 2, y + h - 32), (x + bx + bw // 2 + 14, y + h - 20),
                   (x + bx + bw // 2, y + h - 20)], fill=(255, 250, 240))
        for fx in range(bx + 8, bx + bw - 6, 10):
            d.ellipse([x + fx, y + h - 26, x + fx + 4, y + h - 22], fill=(30, 30, 30))

SCENES = {"nz": scene_nz, "eu": scene_eu, "drone": scene_drone,
          "tanker": scene_tanker, "refinery": scene_refinery,
          "gaza": scene_gaza, "stocks": scene_stocks, "storm": scene_storm,
          "chip": scene_chip, "ebola": scene_ebola, "mecca": scene_mecca,
          "latvia": scene_latvia, "factory": scene_factory,
          "power": scene_power, "boats": scene_boats}


# ---------------- world map: dotted tan continents ----------------
MAP_FILL = TAN  # tan, never green schematic

CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
                  (-85, 70), (-75, 62), (-60, 55), (-55, 47), (-70, 42),
                  (-75, 35), (-80, 25), (-85, 20), (-90, 15), (-95, 18),
                  (-105, 20), (-115, 28), (-125, 40), (-125, 50),
                  (-140, 60), (-155, 58), (-165, 60)],
    "Greenland": [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70),
                  (-30, 75), (-45, 76), (-55, 73)],
    "S America": [(-80, 10), (-75, 5), (-60, 5), (-50, 0), (-35, -8),
                  (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55),
                  (-73, -40), (-72, -20), (-77, -12), (-80, -5)],
    "Africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
               (35, 28), (40, 15), (48, 11), (51, 12), (43, 0), (40, -10),
               (35, -18), (32, -28), (20, -35), (15, -27), (12, -18),
               (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
               (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
               (30, 70), (25, 71), (18, 69), (12, 65), (5, 60), (-5, 58),
               (-10, 54), (-10, 48), (-10, 40)],
    "Asia": [(30, 70), (40, 72), (60, 72), (80, 73), (100, 75), (120, 73),
             (140, 72), (160, 70), (178, 66), (170, 60), (162, 55),
             (158, 50), (142, 45), (140, 40), (130, 35), (127, 33),
             (122, 30), (120, 25), (110, 20), (105, 10), (100, 8),
             (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (65, 25),
             (60, 25), (55, 26), (50, 29), (48, 30), (44, 29), (40, 32),
             (35, 36), (30, 36), (28, 40), (30, 45), (30, 55)],
    "Australia": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
                  (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
                  (153, -27), (150, -22), (146, -19), (142, -11), (137, -12),
                  (132, -12), (126, -14), (122, -17), (118, -20)],
}


def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            xin = (x2 - x1) * (py - y1) / (y2 - y1) + x1
            if px < xin:
                inside = not inside
    return inside


# pins: story number -> (lon, lat, city, check box lon/lat)
PINS = [
    (3, 30.5, 50.4, "KYIV", (27, 34), (47, 54)),
    (2, 4.4, 50.9, "BRUSSELS", (1, 8), (47, 54)),
    (1, 174.8, -41.3, "WELLINGTON", (170, 179), (-45, -37)),
    (4, 56.5, 26.5, "HORMUZ", (52, 61), (22, 31)),
    (7, 116.4, 39.9, "BEIJING", (112, 121), (36, 44)),
    (10, 15.3, -4.3, "KINSHASA", (11, 20), (-8, 0)),
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 224, 200))
    lon0, lon1, lat0, lat1 = -170, 190, 75, -60

    def proj(lon, lat):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        return px, py

    polys = []
    for pts in CONTINENTS.values():
        pp = [proj(lon, lat) for lon, lat in pts]
        polys.append(pp)
        d.polygon(pp, fill=MAP_FILL, outline=TAN_D)
    # dotted texture: dots only on land
    step = 6
    gy = y + 3
    while gy < y + h - 2:
        gx = x + 3
        while gx < x + w - 2:
            lon = lon0 + (gx - x) / w * (lon1 - lon0)
            lat = lat0 - (gy - y) / h * (lat0 - lat1)
            if any(point_in_poly(lon, lat, pts) for pts in CONTINENTS.values()):
                d.ellipse([gx, gy, gx + 1.6, gy + 1.6], fill=TAN_D)
            gx += step
        gy += step
    # numbered pins (number = story number)
    for num, lon, lat, city, lonbox, latbox in PINS:
        assert lonbox[0] <= lon <= lonbox[1] and latbox[0] <= lat <= latbox[1], \
            "pin %d not at %s" % (num, city)
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = sans_b(9)
        d.text((px - f.getlength(str(num)) / 2, py - 6), str(num),
               font=f, fill=(255, 255, 255))


# ---------------- content (all verified in KANON-20261127) ----------------
NUMBERS = [
    ("155", "DRONES OVER UKRAINE"),
    ("110", "SHOT DOWN"),
    ("27", "LOCATIONS HIT"),
    ("\u20ac45BN", "EU LOAN STALLED"),
    ("65\u201365", "NZ PARLIAMENT"),
    ("$97.71", "BRENT CRUDE"),
]

REGIONS = [("EUROPE", 18, NAVY), ("MIDDLE EAST", 5, RED),
           ("AMERICAS", 5, TEAL), ("OCEANIA", 4, GOLD_D),
           ("ASIA-PAC", 3, SLATE), ("AFRICA", 1, BROWN)]

HEROES = [
    dict(num=1, scene="nz", tag="OCEANIA \u00b7 ELECTION \u2014 RNZ",
         badge="O",
         head="Hung at 65\u201365: no bloc can govern",
         deck="Official count: National bloc 65, other bloc 65 of 130. "
              "66 needed. Opportunity (7) decides who governs.",
         why="WHY IT MATTERS: A kingmaker, not a winner, picks "
             "New Zealand's next government."),
    dict(num=2, scene="eu", tag="EUROPE \u00b7 SUMMIT \u2014 OPENCHRONICLE",
         badge="C",
         head="EU summit ends with no deal on \u20ac45bn",
         deck="After 12+ hours, leaders fail on the 2028\u20132034 budget "
              "and the Ukraine loan. 24 of 27 backed it.",
         why="WHY IT MATTERS: Ukraine's funding and the EU budget "
             "both stall into December."),
    dict(num=3, scene="drone", tag="EUROPE \u00b7 UKRAINE \u2014 KYIV POST",
         badge="C",
         head="Russia fires 155 drones at Ukraine",
         deck="83 jet-powered Shaheds; air defences down 110. Strikes hit "
              "27 sites in 9 regions; power exports stop.",
         why="WHY IT MATTERS: The largest drone night of the week "
             "hits energy and rail."),
]

CARDS = [
    dict(num=4, scene="tanker", tag="MIDDLE EAST \u00b7 ENERGY", badge="R",
         head="Tanker scare lifts Brent to $97.71",
         deck="Hormuz incident report rattles supply; oil jumps on Friday.",
         source="OPENCHRONICLE"),
    dict(num=5, scene="refinery", tag="MIDDLE EAST \u00b7 SAUDI ARABIA", badge="R",
         head="Houthis hit Aramco refinery in Jazan",
         deck="One Nepali worker killed Thu 26 Nov; plant partly halted.",
         source="BRIEF DAILY"),
    dict(num=6, scene="gaza", tag="MIDDLE EAST \u00b7 GAZA", badge="R",
         head="Israeli strikes kill 10 in Gaza",
         deck="Dead counted on Thu 26 Nov; Hamas weighs reply.",
         source="BRIEF DAILY"),
    dict(num=7, scene="stocks", tag="ASIA-PACIFIC \u00b7 MARKETS", badge="C",
         head="China stocks jump 4.2%",
         deck="Biggest surge in two years as shares rally on Friday.",
         source="BRIEF DAILY"),
    dict(num=8, scene="storm", tag="AMERICAS \u00b7 WEATHER", badge="C",
         head="Thanksgiving storm cuts power to ~1M",
         deck="US East Coast outages and flight delays after the storm.",
         source="BRIEF DAILY"),
    dict(num=9, scene="chip", tag="ASIA-PACIFIC \u00b7 TECH", badge="R",
         head="Nvidia Blackwell chips found in China",
         deck="Top chips surface at a firm under US investigation.",
         source="BRIEF DAILY"),
    dict(num=10, scene="ebola", tag="AFRICA \u00b7 HEALTH", badge="C",
         head="Ebola in Congo passes 12,000 cases",
         deck="Death toll reaches 5,904 as the outbreak grows.",
         source="BRIEF DAILY"),
    dict(num=11, scene="mecca", tag="MIDDLE EAST \u00b7 DEFENCE", badge="C",
         head="Erdogan ratifies Mecca defence pact",
         deck="An attack on one is an attack on all three.",
         source="NEWS DIGEST"),
    dict(num=12, scene="latvia", tag="EUROPE \u00b7 SECURITY", badge="R",
         head="Mystery drone enters Latvian airspace",
         deck="NATO jets scramble as warnings sound in Ludza.",
         source="REUTERS"),
    dict(num=13, scene="factory", tag="EUROPE \u00b7 UKRAINE", badge="R",
         head="Ukraine hits Tula rocket-fuel plant",
         deck="Drones strike Yefremov rubber works overnight.",
         source="ARGUS"),
    dict(num=14, scene="power", tag="EUROPE \u00b7 CRIMEA", badge="R",
         head="Blackout hits Sevastopol",
         deck="Power curbs may last up to 10 days after strikes.",
         source="ARGUS"),
    dict(num=15, scene="boats", tag="EUROPE \u00b7 MIGRATION", badge="C",
         head="2,000 migrants reach Canary Islands",
         deck="Fifteen boats land in 24 hours, most on El Hierro.",
         source="BRIEF DAILY"),
]

ALSO = [
    (16, "US cyber breach hits Air Force systems", "R"),
    (17, "Russian sabotage in Europe up 16% \u2014 IISS", "C"),
    (18, "Trump: 80,000 US troops to stay in Europe (26 Nov)", "R"),
    (19, "Poland weighs no-fly zone on Ukraine border", "R"),
    (20, "Trump softens joint NATO statement wording", "R"),
    (21, "NFL: three Thanksgiving games end late (26 Nov)", "C"),
    (22, "De Cos named next ECB president", "C"),
    (23, "Zelenskyy: Putin \u2018friend\u2019 is \u2018like treating Hitler as a friend\u2019", "C"),
    (24, "Zelenskyy warns of more Russian strikes on power grid", "C"),
    (25, "Macron: no budget reopening after 31 Dec", "C"),
    (26, "Fico: \u2018We\u2019ve done enough\u2019 on Ukraine aid", "C"),
    (27, "Loan split: Bulgaria only civilian; 3 states refuse", "C"),
    (28, "Wairarapa flips to Labour by 81 votes", "O"),
    (29, "Hamilton East flips to Labour by 173 votes", "O"),
    (30, "Labour wins party vote 29.88% to 28.35%", "O"),
    (31, "IRGC says it drove off US F-16 near Hengam", "CL"),
    (32, "Ukraine hits Marinovka airfield and Subkhankulovo station", "R"),
    (33, "Pakistan hosts Islamabad talks on Mecca pact", "C"),
    (34, "Ukraine halts power exports after grid strikes", "C"),
    (35, "One killed in Zaporizhzhia strike", "C"),
    (36, "83 of the 155 drones were jet-powered Shaheds", "C"),
]

DATE_CHECK_EXCLUDED = (
    "Excluded \u2014 not 27 Nov: IRGC mine claim, Hormuz 25\u201326 Nov \u00b7 "
    "Huawei guilty verdict 24 Nov \u00b7 COP31 fails 22 Nov \u00b7 "
    "Macy\u2019s parade postponed 25 Nov \u00b7 Trump tariffs 25 Nov \u00b7 "
    "SpaceX Starmind 25 Nov")
DATE_CHECK_NOTYET = "NOT YET: COP31 final vote \u00b7 New Zealand re-election (if no deal is struck)"
DC_BORDER = RED

HOW_SURE = [("O", "OFFICIAL \u2014 on the record"),
            ("C", "CONFIRMED \u2014 2+ outlets"),
            ("R", "REPORTED \u2014 1 outlet"),
            ("CL", "CLAIM \u2014 one side, unverified")]


# ---------------- layout ----------------

def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 14
    CW = W - 2 * M

    # kicker
    d.text((M, 8), "THE WORLD IN ONE DAY", font=sans_b(15), fill=NAVY)
    kr = "36 STORIES \u00b7 6 REGIONS"
    d.text((W - M - sans_b(13).getlength(kr), 10), kr, font=sans_b(13), fill=MUTED)
    d.line([(M, 30), (W - M, 30)], fill=NAVY, width=2)

    # giant serif date title (largest text on the page)
    title_f = serif_b(80)
    assert title_f.size == 80
    d.text((M, 34), "Friday", font=serif(38), fill=NAVY)
    d.text((M, 70), "27 November 2026", font=title_f, fill=RED)
    d.line([(M, 154), (W - M, 154)], fill=LINE, width=1)

    # strip of 6 numbers
    assert len(NUMBERS) == 6
    y0, y1 = 158, 204
    cw = CW // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = M + i * cw
        if i:
            d.line([(x, y0 + 4), (x, y1 - 4)], fill=LINE, width=1)
        nf = sans_b(30)
        center(d, x + cw // 2, y0 + 2, num, nf, RED if i == 4 else NAVY)
        for j, ln in enumerate(wrap(label, sans_b(10), cw - 10)):
            center(d, x + cw // 2, y0 + 34 + j * 11, ln, sans_b(10), MUTED)
    d.line([(M, y1 + 2), (W - M, y1 + 2)], fill=NAVY, width=1)

    # region bar (min segment width so every label fits)
    y0, y1 = 210, 232
    total = sum(c for _, c, _ in REGIONS)
    assert total == 36
    widths = [max(60, int(CW * c / total)) for _, c, _ in REGIONS]
    widths[0] += CW - sum(widths)
    x = M
    for (name, cnt, col), wd in zip(REGIONS, widths):
        d.rectangle([x, y0, x + wd, y1], fill=col)
        lab = "%s %d" % (name, cnt)
        f = sans_b(10)
        if f.getlength(lab) <= wd - 6:
            d.text((x + (wd - f.getlength(lab)) / 2, y0 + 5), lab,
                   font=f, fill=(255, 255, 255))
        x += wd

    # heroes: 3 equal columns, art on top
    hy, hh = 238, 220
    hw = (CW - 12) // 3
    for i, hro in enumerate(HEROES):
        x = M + i * (hw + 6)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER,
                    outline=LINE, width=1)
        SCENES[hro["scene"]](d, x + 1, hy + 1, hw - 2, 96)
        badge(d, x + hw - 22, hy + 6, hro["badge"])
        d.rectangle([x + 6, hy + 6, x + 26, hy + 19], fill=NAVY)
        center(d, x + 16, hy + 7, "%02d" % hro["num"], sans_b(10),
               (255, 255, 255))
        d.text((x + 6, hy + 101), hro["tag"], font=sans_b(10), fill=RED)
        lines = wrap(hro["head"], serif_b(19), hw - 12)[:2]
        yy = hy + 115
        for ln in lines:
            d.text((x + 6, yy), ln, font=serif_b(19), fill=NAVY)
            yy += 21
        lines = wrap(hro["deck"], sans(11), hw - 12)[:2]
        yy = hy + 159
        for ln in lines:
            d.text((x + 6, yy), ln, font=sans(11), fill=INK)
            yy += 13
        lines = wrap(hro["why"], sans(9), hw - 12)[:2]
        yy = hy + 187
        for ln in lines:
            d.text((x + 6, yy), ln, font=sans(9), fill=MUTED)
            yy += 11

    # cards: 6 columns x 2 rows, art ~40% of card height
    cy, ch, cart = 464, 124, 50
    assert cart >= int(0.40 * ch)
    cwid = (CW - 5 * 4) // 6
    for i, c in enumerate(CARDS):
        assert c["source"], "card %d needs a source" % c["num"]
        row, col = divmod(i, 6)
        x = M + col * (cwid + 4)
        y = cy + row * (ch + 4)
        d.rectangle([x, y, x + cwid, y + ch], fill=PAPER, outline=LINE, width=1)
        SCENES[c["scene"]](d, x + 1, y + 1, cwid - 2, cart)
        badge(d, x + cwid - 20, y + 4, c["badge"], size=12)
        d.text((x + 5, y + cart + 3), c["tag"], font=sans_b(8), fill=RED)
        lines = wrap(c["head"], sans_b(12), cwid - 10)[:2]
        yy = y + cart + 14
        for ln in lines:
            d.text((x + 5, yy), ln, font=sans_b(12), fill=NAVY)
            yy += 13
        lines = wrap(c["deck"], sans(10), cwid - 10)[:2]
        yy = y + cart + 41
        for ln in lines:
            d.text((x + 5, yy), ln, font=sans(10), fill=INK)
            yy += 11
        d.text((x + 5, y + ch - 11), "%02d \u00b7 %s" % (c["num"], c["source"]),
               font=sans_b(8), fill=MUTED)

    # ALSO (3 columns) + map (bottom right)
    ay = 722
    d.text((M, ay), "ALSO \u2014 21 MORE STORIES", font=sans_b(13), fill=NAVY)
    d.line([(M, ay + 18), (M + 632, ay + 18)], fill=NAVY, width=1)
    colw = 206
    for i, (num, txt, b) in enumerate(ALSO):
        col, row = divmod(i, 7)
        x = M + col * (colw + 6)
        y = ay + 24 + row * 21
        badge(d, x, y, b, size=11)
        lines = wrap("%d. %s" % (num, txt), sans(9), colw - 16)[:2]
        yy = y
        for ln in lines:
            d.text((x + 16, yy), ln, font=sans(9), fill=INK)
            yy += 10
    mx = M + 642
    mw = W - M - mx
    d.text((mx, ay), "WHERE IT HAPPENED", font=sans_b(13), fill=NAVY)
    d.line([(mx, ay + 18), (W - M, ay + 18)], fill=NAVY, width=1)
    draw_map(d, mx, ay + 24, mw, 148)
    assert MAP_FILL == TAN and MAP_FILL != (0, 128, 0)

    # DATE CHECK: red-border box + HOW SURE legend
    dy, dh = 898, 64
    dw = 660
    d.rectangle([M, dy, M + dw, dy + dh], outline=DC_BORDER, width=2,
                fill=PAPER)
    assert DC_BORDER == RED
    d.text((M + 8, dy + 5), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
           font=sans_b(11), fill=RED)
    lines = wrap(DATE_CHECK_EXCLUDED, sans(9), dw - 16)
    yy = dy + 20
    for ln in lines:
        d.text((M + 8, yy), ln, font=sans(9), fill=INK)
        yy += 11
    d.text((M + 8, yy), DATE_CHECK_NOTYET, font=sans_b(9), fill=RED)
    hx = M + dw + 8
    hw2 = W - M - hx
    d.rectangle([hx, dy, hx + hw2, dy + dh], outline=NAVY, width=1, fill=PAPER)
    assert len(HOW_SURE) == 4
    d.text((hx + 8, dy + 5), "HOW SURE?", font=sans_b(11), fill=NAVY)
    yy = dy + 20
    for letter, desc in HOW_SURE:
        badge(d, hx + 8, yy, letter, size=11)
        d.text((hx + 30, yy), desc, font=sans(9), fill=INK)
        yy += 11

    # footer
    fy = 968
    center(d, W // 2, fy,
           "Sources: Kyiv Post \u00b7 RNZ \u00b7 Electoral Commission NZ \u00b7 "
           "BBC \u00b7 Reuters \u00b7 AP \u00b7 AFP \u00b7 Argus \u00b7 Brief Daily "
           "\u00b7 OpenChronicle \u00b7 News Digest",
           sans(9), MUTED)
    center(d, W // 2, fy + 12,
           "Scenes are drawn illustrations, not photographs. Compiled after "
           "Friday 27 November 2026 ended (UTC).",
           sans(9), MUTED)
    d.line([(M, fy + 26), (W - M, fy + 26)], fill=LINE, width=1)
    center(d, W // 2, fy + 30, "THE WORLD IN ONE DAY \u00b7 FRIDAY 27 NOVEMBER 2026",
           sans_b(10), NAVY)
    return img


def main():
    assert 3 + len(CARDS) + len(ALSO) == 36, "story count must be 36"
    img = build()
    out = os.environ.get("GEN_OUT", "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
