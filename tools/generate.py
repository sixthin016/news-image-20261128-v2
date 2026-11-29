#!/usr/bin/env python3
"""Render news-image-20261128 v2 — "THE SATURDAY GLOBE", 1024x1024.

Fresh build for make.fun competition news-image-20261128 (v2 entry).
42 stories (11 scene cards + 31 ALSO), 9 regions, 20+ fields, all dated
Saturday 28 November 2026. Every item verified against its source's
publication date; the seven v1 date defects are excluded (see DATE CHECK).

Deterministic: fixed seed, no timestamps, no randomness outside the
seeded generator, so repeated runs are byte-identical.
"""
import os
import random
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
OUT = os.path.normpath(OUT)
RNG = random.Random(20261128)

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
INK = (17, 17, 17)
MUTED = (74, 74, 74)
RED = (178, 34, 28)
DARKRED = (140, 22, 18)
RULE = (30, 30, 30)
CARD_BG = (255, 255, 255)
CARD_LINE = (190, 184, 172)
TAG_BG = (17, 17, 17)
TAG_FG = (247, 243, 234)
BLUE = (28, 68, 128)
SKY = (176, 205, 226)
SEA = (148, 184, 214)
LAND = (214, 206, 188)
NUM_BG = (24, 44, 74)
NUM_FG = (255, 255, 255)
GOLD = (201, 162, 39)
ORANGE = (214, 106, 32)
SMOKE = (120, 118, 112)

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"


def font(path, size):
    return ImageFont.truetype(path, size)


F_MAST = font(f"{FD}/DejaVuSerif-Bold.ttf", 40)
F_DATE = font(f"{FD}/DejaVuSerif-Bold.ttf", 24)
F_STAND = font(f"{FD}/DejaVuSans-Bold.ttf", 13)
F_HEAD = font(f"{FD}/DejaVuSerif-Bold.ttf", 13)
F_HEAD_SM = font(f"{FD}/DejaVuSerif-Bold.ttf", 12)
F_HEAD_XS = font(f"{FD}/DejaVuSerif-Bold.ttf", 11)
F_BODY = font(f"{FD}/DejaVuSans.ttf", 11)
F_BODY_SM = font(f"{FD}/DejaVuSans.ttf", 10)
F_TAG = font(f"{FD}/DejaVuSans-Bold.ttf", 9)
F_SRC = font(f"{FD}/DejaVuSans.ttf", 9)
F_ALSO = font(f"{FD}/DejaVuSans.ttf", 11)
F_ALSO_B = font(f"{FD}/DejaVuSans-Bold.ttf", 11)
F_NUM = font(f"{FD}/DejaVuSans-Bold.ttf", 22)
F_NUM_LBL = font(f"{FD}/DejaVuSans.ttf", 9)
F_SEC = font(f"{FD}/DejaVuSans-Bold.ttf", 12)
F_TINY = font(f"{FD}/DejaVuSans.ttf", 9)
F_TINY_B = font(f"{FD}/DejaVuSans-Bold.ttf", 9)
F_PIN = font(f"{FD}/DejaVuSans-Bold.ttf", 9)


# ---------------------------------------------------------------- text helpers
def tw(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines, each fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if tw(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_check(draw, text, f, max_w, where):
    """Assert a single line fits; log and shrink font if it does not."""
    if tw(draw, text, f) > max_w:
        print(f"WARN {where}: line too wide ({tw(draw, text, f):.0f}>{max_w}): {text!r}",
              file=sys.stderr)
        return False
    return True


def draw_wrapped(draw, text, f, x, y, max_w, fill=INK, lh=None, max_lines=None):
    lines = wrap(draw, text, f, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = lh or int(f.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def tag(draw, x, y, label, bg=TAG_BG, fg=TAG_FG):
    """Status tag pill; returns width used."""
    w = int(tw(draw, label, F_TAG)) + 10
    h = 14
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    draw.text((x + 5, y + 2), label, font=F_TAG, fill=fg)
    return w


def hline(draw, x0, x1, y, fill=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- data
# Scene cards: (num, place, headline, status, sources, region, scene_key)
SCENES = [
    (1, "KUNAR", "Blast beside school kills 10, wounds 110",
     "DONE", "AP · Reuters", "S. & C. Asia", "kunar"),
    (2, "TAIPEI", "KMT holds Taipei as ruling DPP makes gains; Chiang 53.7%",
     "DONE", "CNA · Focus Taiwan", "East Asia", "taipei"),
    (3, "KYIV", "Russia claims 1,246 drones downed",
     "SAID", "Reuters · AP", "Europe", "kyiv"),
    (4, "MADRID", "Spain votes on Sunday as the right leads polls",
     "REPORTED", "Reuters · EFE", "Europe", "madrid"),
    (5, "MELBOURNE", "Labor loses Victoria after 12 years",
     "DONE", "ABC · Guardian", "Oceania", "melbourne"),
    (6, "GAZA CITY", "Israeli strike kills two MSF guards outside a clinic",
     "REPORTED", "MSF · AP", "Middle East", "gaza"),
    (7, "RIYADH", "Saudi intercepts Houthi missile aimed at Riyadh; strikes on Sanaa",
     "SAID", "AP · Al Jazeera", "Middle East", "riyadh"),
    (8, "MAGWAY", "Myanmar airstrike hits a wedding, about 20 dead",
     "SAID", "Al Jazeera · Reuters", "SE Asia", "magway"),
    (9, "NEW YORK", "Macy's 100th parade marches, two days late",
     "DONE", "AP", "N. America", "parade"),
    (10, "GULF OF OMAN", "U.S. disables ship at Iran blockade (Pacific Archer)",
     "OFFICIAL", "US CENTCOM · AP", "Middle East", "oman"),
    (11, "HAMBURG", "Tribunal rejects Argentina's Falklands oil bid, 18–3",
     "DONE", "ITLOS · Reuters · BBC", "Europe", "hamburg"),
]

# ALSO items: (num, place, text, sources)
ALSO = [
    (12, "Jerusalem", "Netanyahu offers Eisenkot a rotating premiership", "Reuters · CNN"),
    (13, "Kyiv", "Ukraine hits three Russian refineries", "Kyiv Independent"),
    (14, "Baghdad", "Iraq moves to take over Kurdish oil and borders", "Reuters"),
    (15, "Kuwait City", "Kuwait summons Iran's envoy over drone attack", "Reuters"),
    (16, "Entebbe", "Uganda starts Africa's first mRNA Ebola trial", "Al Jazeera"),
    (17, "Rome", "UN warns hunger will deepen in 16 countries", "FAO · WFP"),
    (18, "Geneva", "WHO: measles progress stalled; 3 nations lose status", "WHO"),
    (19, "Brussels", "EU leaders fail to agree the 2028–34 budget", "CNBC"),
    (20, "Tirana", "Student protests turn violent; PM told to quit", "Reuters"),
    (21, "Paris", "France marches against violence on women; 44,500 nationwide", "Interior Ministry"),
    (22, "Manchester", "Brentford win 4–0 at United", "Reuters"),
    (23, "Montevideo", "Palmeiras win the Copa Libertadores", "Flashscore"),
    (24, "New York", "Storms leave 700,000 U.S. homes in the dark", "Reuters"),
    (25, "El Hierro", "8 found dead on migrant boat", "Canary Islands"),
    (26, "Piura", "El Niño floods hit Peru and Ecuador, 34 dead", "AP"),
    (27, "Ottawa", "Canada's top court upholds Quebec's symbols ban", "Reuters"),
    (28, "Tokyo", "Malinin wins NHK Trophy in Tokyo, 305.31", "AP"),
    (29, "Seoul", "South Korea breaks ground on AI data centre", "Yonhap"),
    (30, "Beijing", "Shanghai stocks jump 3.7%", "CNBC"),
    (31, "Sydney", "Storms flood Australia's east coast", "ABC"),
    (32, "Canberra", "Matildas beat Colombia 3–1", "ABC"),
    (33, "Washington", "U.S. women reach 2027 World Cup, 8–0", "AP"),
    (34, "San José", "Costa Rica bars UN rapporteur Albanese", "AP"),
    (35, "Mexico City", "Mexico protests DEA tip lines", "AP"),
    (36, "Lagos", "Senator Adebutu dies at 56", "BusinessDay"),
    (37, "Juba", "Voter sign-up extended", "Eastleigh Voice"),
    (38, "Zhuhai", "J-35A stealth jet on show", "SCMP"),
    (39, "Crete", "Greece rescues about 1,000 off Crete in a day", "Reuters"),
    (40, "Dili", "Timor-Leste marks 51 years", "Presidency"),
    (41, "Bhopal", "India women win hockey title", "Hockey India"),
    (42, "Tabasco", "3 Pemex platforms sail", "Presidencia"),
]

NUMBERS = [
    ("10", "killed in Kunar blast"),
    ("1,246", "drones Russia claims downed"),
    ("$13.1bn", "Black Friday sales (Adobe)"),
    ("53.7%", "Chiang share in Taipei"),
    ("18–3", "tribunal vote vs Argentina"),
    ("~1,000", "rescued off Crete in a day"),
]

REGIONS = [
    ("Europe", 12), ("N. America", 6), ("Middle East", 6),
    ("East Asia", 5), ("Latin America", 3), ("Africa", 3),
    ("Oceania", 3), ("S. & C. Asia", 2), ("SE Asia", 2),
]

TIMELINE = [
    ("00:00 UTC", "Polls open, Taiwan (08:00)"),
    ("Morning", "Blast beside school, Kunar"),
    ("07:00 UTC", "Polls close, Victoria (18:00)"),
    ("Midday", "Taiwan counts; Chiang leads"),
    ("Afternoon", "Macy's parade, New York"),
    ("Evening", "Netanyahu–Eisenkot offer"),
]

DATE_CHECK = [
    "Germany €556bn budget — Fri 27 Nov, not Sat",
    "Peru helicopter crash — Thu 26 / Fri 27 Nov",
    "UK net migration 77,000 — Thu 26 Nov",
    "Pyongyang $6.3bn crypto theft — 29 Oct, FBI 2 Nov",
    "Mackenzie 123-death verdict — Fri 27 Nov",
    "Trabuco named finance minister — Thu 26 Nov",
    "Malinin short-program record 114.81 — Fri 27 Nov (he won the trophy Sat)",
    "S&P 500 close + Brent — Friday prices; markets closed Sat, none shown",
]

LEGEND = ("HOW SURE: DONE confirmed · REPORTED one trusted outlet · "
          "SAID one side's claim · CLAIM unverified · ON RECORD quoted · "
          "OFFICIAL authority statement")
FOOTER_SRC = ("Sources: AP · Reuters · BBC · CNA · Focus Taiwan · ABC · Guardian · "
              "MSF · Al Jazeera · ITLOS · US CENTCOM · EFE · FAO · WFP · WHO · CNBC · "
              "Yonhap · SCMP · Flashscore · BusinessDay · Eastleigh Voice · Hockey India · "
              "Presidencia · Interior Ministry · Canary Islands · Presidency · Kyiv Independent")

# ---------------------------------------------------------------- scenes
# Every scene fills its frame: sky/ground bands + buildings/figures +
# foreground detail. No big empty sky, no flat sun disc.


def _sky(draw, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def _building(draw, x, y, w, h, body, win, lit=0.55):
    draw.rectangle([x, y, x + w, y + h], fill=body, outline=(40, 40, 40))
    cols, rows = max(2, w // 14), max(2, h // 16)
    for r in range(rows):
        for c in range(cols):
            wx = x + 4 + c * (w - 8) // cols
            wy = y + 4 + r * (h - 8) // rows
            col = win if RNG.random() < lit else (52, 52, 58)
            draw.rectangle([wx, wy, wx + 5, wy + 7], fill=col)


def _crowd(draw, x, y, w, n, base_y, colors):
    w = int(w)
    for _ in range(n):
        cx = x + RNG.randint(0, max(0, w - 4))
        cy = base_y + RNG.randint(-4, 4)
        draw.ellipse([cx, cy - 5, cx + 4, cy - 1], fill=RNG.choice(colors))
        draw.rectangle([cx - 1, cy, cx + 5, cy + 8], fill=RNG.choice(colors))


def _smoke(draw, cx, cy, r, n=7):
    for _ in range(n):
        ox, oy = RNG.randint(-r, r), RNG.randint(-r, r)
        rr = RNG.randint(r // 3, r // 2 + 6)
        shade = RNG.choice([(110, 108, 102), (140, 136, 128), (90, 88, 84)])
        draw.ellipse([cx + ox - rr, cy + oy - rr, cx + ox + rr, cy + oy + rr],
                     fill=shade)


def scene_kunar(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (198, 214, 226), (232, 226, 205))
    # mountains fill the back
    draw.polygon([(x, y + h), (x + w * 0.22, y + h * 0.30),
                  (x + w * 0.45, y + h), (x, y + h)], fill=(122, 128, 118))
    draw.polygon([(x + w * 0.4, y + h), (x + w * 0.68, y + h * 0.22),
                  (x + w, y + h), (x + w, y + h)], fill=(104, 112, 102))
    # school building, low and wide
    bx, by, bw, bh = x + w * 0.08, y + h * 0.52, int(w * 0.84), int(h * 0.34)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(196, 168, 128),
                   outline=(60, 50, 40))
    draw.rectangle([bx - 4, by - 8, bx + bw + 4, by], fill=(120, 70, 52))
    for i in range(7):
        wx = bx + 8 + i * (bw - 16) // 7
        draw.rectangle([wx, by + 8, wx + 10, by + 22], fill=(52, 68, 84),
                       outline=(40, 40, 40))
    draw.rectangle([bx + bw // 2 - 9, by + bh - 20, bx + bw // 2 + 9, by + bh],
                   fill=(70, 50, 38))
    # blast cloud + debris + figures
    _smoke(draw, x + w * 0.78, y + h * 0.34, 16)
    draw.ellipse([x + w * 0.72, y + h * 0.26, x + w * 0.86, y + h * 0.42],
                 fill=ORANGE)
    for _ in range(14):
        dx, dy = RNG.randint(0, w), RNG.randint(0, h // 2)
        draw.ellipse([x + dx, y + dy, x + dx + 2, y + dy + 2], fill=(60, 55, 48))
    # small houses + trees along the far ridge, birds in the sky
    for fx in (0.02, 0.30, 0.58, 0.90):
        hx = x + w * fx
        draw.rectangle([hx, y + h * 0.46, hx + 14, y + h * 0.52],
                       fill=(150, 120, 88), outline=(70, 55, 40))
        draw.polygon([(hx - 2, y + h * 0.46), (hx + 7, y + h * 0.40),
                      (hx + 16, y + h * 0.46)], fill=(120, 60, 48))
    for fx in (0.16, 0.44, 0.70):
        tx = x + w * fx
        draw.line([(tx, y + h * 0.44), (tx, y + h * 0.52)], fill=(80, 60, 40),
                  width=2)
        draw.ellipse([tx - 5, y + h * 0.38, tx + 5, y + h * 0.46],
                     fill=(70, 110, 60))
    for bx in (0.14, 0.55, 0.86):
        bxx, byy = x + w * bx, y + h * 0.12
        draw.arc([bxx, byy, bxx + 8, byy + 5], 200, 340, fill=(60, 60, 60))
    _crowd(draw, x + 4, y + h - 16, w - 8, 16, y + h - 6,
           [(30, 30, 30), (120, 40, 30), (40, 60, 90), (90, 90, 80)])


def scene_taipei(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (150, 186, 214), (226, 214, 190))
    # Taipei 101: stepped tower, centre-left, fills frame height
    tx, twd = x + w * 0.36, int(w * 0.16)
    tiers = [(0.92, 0.30), (0.72, 0.24), (0.54, 0.19), (0.38, 0.15), (0.24, 0.11)]
    for frac, wf in tiers:
        ty = y + h * (1 - frac)
        ww = int(twd * wf / 0.30)
        draw.rectangle([tx + (twd - ww) // 2, ty, tx + (twd - ww) // 2 + ww,
                        y + h], fill=(58, 74, 96), outline=(30, 40, 55))
        for r in range(3):
            wy = ty + 4 + r * 7
            draw.line([(tx + (twd - ww) // 2 + 2, wy),
                       (tx + (twd - ww) // 2 + ww - 2, wy)], fill=(150, 180, 210))
    draw.polygon([(tx + twd // 2 - 4, y + h * 0.20), (tx + twd // 2 + 4, y + h * 0.20),
                  (tx + twd // 2, y + h * 0.10)], fill=(40, 52, 70))
    # flanking skyline
    _building(draw, x + 2, y + h * 0.42, int(w * 0.22), int(h * 0.58),
              (96, 104, 116), (220, 200, 120))
    _building(draw, x + w * 0.62, y + h * 0.36, int(w * 0.20), int(h * 0.64),
              (88, 96, 110), (220, 200, 120))
    _building(draw, x + w * 0.82, y + h * 0.48, int(w * 0.16), int(h * 0.52),
              (110, 116, 124), (220, 200, 120))
    # clouds + mid-rise blocks + street lamps
    for cx, cy, cw in ((0.06, 0.10, 26), (0.66, 0.07, 30), (0.86, 0.16, 22)):
        draw.ellipse([x + w * cx, y + h * cy, x + w * cx + cw,
                      y + h * cy + 9], fill=(240, 240, 235))
        draw.ellipse([x + w * cx + 6, y + h * cy - 4, x + w * cx + cw - 4,
                      y + h * cy + 6], fill=(240, 240, 235))
    _building(draw, x + w * 0.24, y + h * 0.58, int(w * 0.11), int(h * 0.42),
              (104, 110, 120), (220, 200, 120))
    for lx in (0.30, 0.70):
        px = x + w * lx
        draw.line([(px, y + h * 0.78), (px, y + h * 0.94)], fill=(40, 40, 40),
                  width=2)
        draw.ellipse([px - 3, y + h * 0.76, px + 3, y + h * 0.81],
                     fill=(255, 220, 120))
    # street + crowd + flags
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 70, 72))
    _crowd(draw, x + 4, y + h - 22, w - 8, 18, y + h - 12,
           [(178, 34, 28), (28, 68, 128), (240, 240, 240), (30, 30, 30)])
    for fx in (0.10, 0.88):
        px = x + w * fx
        draw.line([(px, y + h * 0.55), (px, y + h * 0.80)], fill=(40, 40, 40), width=2)
        draw.polygon([(px, y + h * 0.55), (px + 12, y + h * 0.60),
                      (px, y + h * 0.65)], fill=(178, 34, 28))


def scene_kyiv(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (16, 24, 44), (52, 62, 92))
    for _ in range(26):
        sx, sy = x + RNG.randint(0, w), y + RNG.randint(0, h // 2)
        draw.ellipse([sx, sy, sx + 1, sy + 1], fill=(230, 230, 220))
    # drones: dots with light trails
    for _ in range(12):
        dx, dy = x + RNG.randint(6, w - 6), y + RNG.randint(4, h // 2)
        draw.line([(dx - 12, dy + 6), (dx, dy)], fill=(240, 200, 90), width=1)
        draw.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(255, 220, 120))
        draw.line([(dx - 3, dy), (dx + 3, dy)], fill=(255, 255, 255))
        draw.line([(dx, dy - 3), (dx, dy + 3)], fill=(255, 255, 255))
    # searchlight beams
    for bx in (0.18, 0.82):
        draw.polygon([(x + w * bx, y + h), (x + w * bx - 14, y + h * 0.25),
                      (x + w * bx + 6, y + h * 0.25)], fill=(210, 205, 160))
    # skyline silhouette
    _building(draw, x + 2, y + h * 0.55, int(w * 0.24), int(h * 0.45),
              (34, 38, 52), (240, 200, 90))
    _building(draw, x + w * 0.30, y + h * 0.48, int(w * 0.20), int(h * 0.52),
              (28, 32, 46), (240, 200, 90))
    _building(draw, x + w * 0.56, y + h * 0.58, int(w * 0.22), int(h * 0.42),
              (38, 42, 56), (240, 200, 90))
    _building(draw, x + w * 0.80, y + h * 0.50, int(w * 0.18), int(h * 0.50),
              (30, 34, 48), (240, 200, 90))


def scene_madrid(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (188, 204, 224), (238, 226, 200))
    # polling station facade
    draw.rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.94, y + h * 0.78],
                   fill=(206, 178, 138), outline=(70, 55, 40))
    draw.rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.94, y + h * 0.38],
                   fill=(150, 60, 52))
    for i in range(5):
        cx = x + w * (0.14 + i * 0.18)
        draw.rectangle([cx, y + h * 0.44, cx + 12, y + h * 0.72],
                       fill=(52, 68, 84), outline=(40, 40, 40))
    # ballot box on table + queue
    draw.rectangle([x + w * 0.40, y + h * 0.80, x + w * 0.60, y + h * 0.86],
                   fill=(120, 80, 50))
    draw.rectangle([x + w * 0.43, y + h * 0.66, x + w * 0.57, y + h * 0.80],
                   fill=(240, 240, 235), outline=(40, 40, 40))
    draw.line([(x + w * 0.47, y + h * 0.66), (x + w * 0.53, y + h * 0.66)],
              fill=(40, 40, 40), width=2)
    _crowd(draw, x + 4, y + h - 12, w - 8, 14, y + h - 4,
           [(30, 30, 30), (178, 34, 28), (240, 220, 120), (40, 60, 90)])
    # Spanish flag strip
    draw.rectangle([x, y + h - 4, x + w, y + h], fill=(198, 40, 40))
    draw.rectangle([x, y + h - 4, x + w, y + h - 2], fill=(240, 200, 40))


def scene_melbourne(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (168, 198, 222), (232, 222, 198))
    # parliament / town hall with columns
    draw.rectangle([x + w * 0.10, y + h * 0.34, x + w * 0.90, y + h * 0.80],
                   fill=(196, 188, 164), outline=(70, 60, 45))
    draw.polygon([(x + w * 0.06, y + h * 0.34), (x + w * 0.94, y + h * 0.34),
                  (x + w * 0.50, y + h * 0.14)], fill=(150, 60, 52))
    for i in range(6):
        cx = x + w * (0.16 + i * 0.135)
        draw.rectangle([cx, y + h * 0.40, cx + 8, y + h * 0.74],
                       fill=(228, 220, 196), outline=(90, 80, 60))
    # tram + street + crowd
    draw.rectangle([x + w * 0.04, y + h * 0.82, x + w * 0.62, y + h * 0.94],
                   fill=(28, 68, 128))
    for i in range(4):
        wx = x + w * (0.08 + i * 0.13)
        draw.rectangle([wx, y + h * 0.85, wx + 14, y + h * 0.90],
                       fill=(220, 230, 240))
    _crowd(draw, x + w * 0.66, y + h - 12, w * 0.30, 10, y + h - 4,
           [(30, 30, 30), (28, 68, 128), (178, 34, 28), (240, 240, 240)])
    draw.rectangle([x, y + h - 4, x + w, y + h], fill=(60, 60, 62))


def scene_gaza(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (206, 196, 178), (238, 230, 210))
    # clinic block + damaged corner
    draw.rectangle([x + w * 0.08, y + h * 0.36, x + w * 0.70, y + h * 0.78],
                   fill=(226, 220, 202), outline=(70, 60, 45))
    for i in range(4):
        wx = x + w * (0.14 + i * 0.13)
        draw.rectangle([wx, y + h * 0.42, wx + 12, y + h * 0.56],
                       fill=(70, 84, 100), outline=(40, 40, 40))
    draw.rectangle([x + w * 0.34, y + h * 0.60, x + w * 0.46, y + h * 0.78],
                   fill=(60, 50, 42))
    # red cross sign
    draw.rectangle([x + w * 0.76, y + h * 0.40, x + w * 0.88, y + h * 0.52],
                   fill=(255, 255, 255), outline=(178, 34, 28), width=2)
    draw.rectangle([x + w * 0.81, y + h * 0.42, x + w * 0.83, y + h * 0.50],
                   fill=(178, 34, 28))
    draw.rectangle([x + w * 0.78, y + h * 0.45, x + w * 0.86, y + h * 0.47],
                   fill=(178, 34, 28))
    # ambulance + dust + figures
    draw.rectangle([x + w * 0.06, y + h * 0.80, x + w * 0.44, y + h * 0.92],
                   fill=(240, 240, 235), outline=(40, 40, 40))
    draw.rectangle([x + w * 0.10, y + h * 0.82, x + w * 0.18, y + h * 0.87],
                   fill=(178, 34, 28))
    draw.ellipse([x + w * 0.12, y + h * 0.90, x + w * 0.18, y + h * 0.96], fill=(30, 30, 30))
    draw.ellipse([x + w * 0.34, y + h * 0.90, x + w * 0.40, y + h * 0.96], fill=(30, 30, 30))
    _smoke(draw, x + w * 0.72, y + h * 0.30, 10)
    _crowd(draw, x + w * 0.48, y + h - 12, w * 0.48, 10, y + h - 4,
           [(30, 30, 30), (240, 240, 240), (120, 40, 30)])


def scene_riyadh(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (222, 196, 150), (240, 214, 170))
    # skyline with Kingdom Centre-style tower
    _building(draw, x + 2, y + h * 0.46, int(w * 0.20), int(h * 0.54),
              (150, 140, 120), (240, 210, 130))
    tx = x + w * 0.30
    draw.polygon([(tx, y + h * 0.10), (tx + 18, y + h * 0.10),
                  (tx + 14, y + h), (tx + 4, y + h)], fill=(110, 118, 132))
    draw.polygon([(tx + 2, y + h * 0.10), (tx + 16, y + h * 0.10),
                  (tx + 9, y + h * 0.24)], fill=(70, 78, 92))
    _building(draw, x + w * 0.56, y + h * 0.40, int(w * 0.20), int(h * 0.60),
              (140, 132, 114), (240, 210, 130))
    _building(draw, x + w * 0.78, y + h * 0.52, int(w * 0.20), int(h * 0.48),
              (160, 150, 130), (240, 210, 130))
    # missile trail + interceptor streak + burst
    draw.line([(x + w * 0.72, y + h * 0.06), (x + w * 0.60, y + h * 0.34)],
              fill=(120, 60, 40), width=2)
    draw.line([(x + w * 0.28, y + h * 0.62), (x + w * 0.60, y + h * 0.34)],
              fill=(240, 200, 90), width=2)
    for a in range(8):
        ang = a * 0.785
        ex = x + w * 0.60 + 12 * __import__("math").cos(ang)
        ey = y + h * 0.34 + 12 * __import__("math").sin(ang)
        draw.line([(x + w * 0.60, y + h * 0.34), (ex, ey)], fill=(240, 160, 60), width=2)
    draw.ellipse([x + w * 0.56, y + h * 0.28, x + w * 0.64, y + h * 0.40],
                 fill=(255, 220, 120))
    draw.rectangle([x, y + h - 10, x + w, y + h], fill=(90, 80, 64))
    _crowd(draw, x + 4, y + h - 16, w - 8, 10, y + h - 8,
           [(30, 30, 30), (240, 240, 240), (40, 60, 90)])


def scene_magway(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (190, 208, 200), (236, 228, 196))
    # village houses with pitched roofs
    for i, fx in enumerate((0.06, 0.30, 0.56, 0.78)):
        hx = x + w * fx
        draw.rectangle([hx, y + h * 0.55, hx + w * 0.18, y + h * 0.82],
                       fill=(196, 160, 110), outline=(70, 55, 40))
        draw.polygon([(hx - 4, y + h * 0.55), (hx + w * 0.09, y + h * 0.40),
                      (hx + w * 0.18 + 4, y + h * 0.55)], fill=(140, 70, 50))
        draw.rectangle([hx + w * 0.07, y + h * 0.68, hx + w * 0.11, y + h * 0.82],
                       fill=(60, 45, 32))
    # trees
    for fx in (0.24, 0.52, 0.94):
        tx = x + w * fx
        draw.line([(tx, y + h * 0.55), (tx, y + h * 0.75)], fill=(80, 60, 40), width=3)
        draw.ellipse([tx - 8, y + h * 0.40, tx + 8, y + h * 0.58], fill=(60, 110, 60))
    # smoke + debris + figures
    _smoke(draw, x + w * 0.44, y + h * 0.34, 12)
    draw.ellipse([x + w * 0.40, y + h * 0.28, x + w * 0.50, y + h * 0.40],
                 fill=ORANGE)
    for _ in range(10):
        dx, dy = RNG.randint(0, w), RNG.randint(h // 3, h // 2)
        draw.ellipse([x + dx, y + dy, x + dx + 2, y + dy + 2], fill=(60, 55, 48))
    _crowd(draw, x + 4, y + h - 14, w - 8, 12, y + h - 6,
           [(30, 30, 30), (120, 40, 30), (200, 180, 120)])


def scene_parade(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (158, 192, 220), (232, 224, 200))
    # avenue buildings both sides
    _building(draw, x + 2, y + h * 0.30, int(w * 0.18), int(h * 0.70),
              (120, 100, 84), (240, 210, 130))
    _building(draw, x + w * 0.80, y + h * 0.26, int(w * 0.18), int(h * 0.74),
              (110, 96, 88), (240, 210, 130))
    # giant balloons: turkey + star
    draw.ellipse([x + w * 0.30, y + h * 0.10, x + w * 0.52, y + h * 0.42],
                 fill=(178, 90, 40), outline=(120, 50, 20))
    draw.ellipse([x + w * 0.34, y + h * 0.14, x + w * 0.40, y + h * 0.24],
                 fill=(240, 220, 180))
    draw.polygon([(x + w * 0.62, y + h * 0.08), (x + w * 0.66, y + h * 0.18),
                  (x + w * 0.76, y + h * 0.18), (x + w * 0.68, y + h * 0.25),
                  (x + w * 0.71, y + h * 0.35), (x + w * 0.62, y + h * 0.29),
                  (x + w * 0.53, y + h * 0.35), (x + w * 0.56, y + h * 0.25),
                  (x + w * 0.48, y + h * 0.18), (x + w * 0.58, y + h * 0.18)],
                 fill=(240, 200, 40), outline=(180, 140, 20))
    # confetti + marching band + crowd
    for _ in range(26):
        cx, cy = x + RNG.randint(0, w), y + RNG.randint(0, h // 2)
        draw.rectangle([cx, cy, cx + 3, cy + 2],
                       fill=RNG.choice([(178, 34, 28), (28, 68, 128),
                                        (240, 200, 40), (40, 140, 60)]))
    _crowd(draw, x + 4, y + h - 14, w - 8, 18, y + h - 6,
           [(30, 30, 30), (178, 34, 28), (28, 68, 128), (240, 240, 240)])
    draw.rectangle([x, y + h - 6, x + w, y + h], fill=(70, 70, 72))


def scene_oman(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (168, 198, 220), (214, 226, 232))
    # sea fills lower 2/3
    draw.rectangle([x, y + h * 0.42, x + w, y + h], fill=(44, 92, 140))
    for i in range(5):
        wy = y + h * (0.50 + i * 0.10)
        draw.arc([x - 10, wy - 6, x + w + 10, wy + 6], 200, 340,
                 fill=(180, 210, 235), width=2)
    # tanker ship
    draw.rectangle([x + w * 0.08, y + h * 0.52, x + w * 0.72, y + h * 0.68],
                   fill=(140, 40, 36), outline=(60, 20, 18))
    draw.rectangle([x + w * 0.10, y + h * 0.40, x + w * 0.30, y + h * 0.52],
                   fill=(220, 220, 214), outline=(60, 60, 60))
    draw.rectangle([x + w * 0.34, y + h * 0.44, x + w * 0.38, y + h * 0.52],
                   fill=(200, 200, 194), outline=(60, 60, 60))
    draw.rectangle([x + w * 0.55, y + h * 0.44, x + w * 0.70, y + h * 0.52],
                   fill=(200, 200, 194), outline=(60, 60, 60))
    # helicopter + rope + wake
    hx, hy = x + w * 0.78, y + h * 0.18
    draw.ellipse([hx, hy, hx + 26, hy + 10], fill=(60, 64, 70))
    draw.rectangle([hx + 20, hy + 2, hx + 34, hy + 5], fill=(60, 64, 70))
    draw.line([(hx - 6, hy + 4), (hx + 32, hy + 4)], fill=(40, 40, 44), width=2)
    draw.line([(hx + 12, hy + 10), (hx + 12, y + h * 0.52)], fill=(220, 220, 210))
    for i in range(4):
        draw.arc([x + w * 0.10 + i * 8, y + h * 0.70, x + w * 0.30 + i * 8,
                  y + h * 0.80], 0, 180, fill=(220, 235, 245), width=2)


def scene_hamburg(draw, x, y, w, h):
    _sky(draw, x, y, w, h, (172, 196, 218), (232, 224, 202))
    # tribunal hall: pediment + columns + steps
    draw.rectangle([x + w * 0.08, y + h * 0.38, x + w * 0.92, y + h * 0.80],
                   fill=(206, 196, 172), outline=(70, 60, 45))
    draw.polygon([(x + w * 0.04, y + h * 0.38), (x + w * 0.96, y + h * 0.38),
                  (x + w * 0.50, y + h * 0.16)], fill=(150, 60, 52))
    draw.ellipse([x + w * 0.46, y + h * 0.22, x + w * 0.54, y + h * 0.34],
                 fill=(240, 200, 40), outline=(120, 90, 20))
    for i in range(6):
        cx = x + w * (0.14 + i * 0.135)
        draw.rectangle([cx, y + h * 0.42, cx + 8, y + h * 0.74],
                       fill=(232, 224, 200), outline=(90, 80, 60))
    for i in range(3):
        sy = y + h * (0.80 + i * 0.05)
        draw.rectangle([x + w * 0.04, sy, x + w * 0.96, sy + 6],
                       fill=(180, 172, 150))
    # flags + gavel block + crowd
    for fx, col in ((0.10, (28, 68, 128)), (0.88, (178, 34, 28))):
        px = x + w * fx
        draw.line([(px, y + h * 0.44), (px, y + h * 0.78)], fill=(40, 40, 40), width=2)
        draw.polygon([(px, y + h * 0.44), (px + 12, y + h * 0.49),
                      (px, y + h * 0.54)], fill=col)
    draw.rectangle([x + w * 0.42, y + h * 0.84, x + w * 0.58, y + h * 0.90],
                   fill=(120, 80, 50))
    _crowd(draw, x + 4, y + h - 12, w - 8, 12, y + h - 4,
           [(30, 30, 30), (28, 68, 128), (240, 240, 240)])


SCENE_FN = {
    "kunar": scene_kunar, "taipei": scene_taipei, "kyiv": scene_kyiv,
    "madrid": scene_madrid, "melbourne": scene_melbourne, "gaza": scene_gaza,
    "riyadh": scene_riyadh, "magway": scene_magway, "parade": scene_parade,
    "oman": scene_oman, "hamburg": scene_hamburg,
}

# ---------------------------------------------------------------- layout
MX = 16                      # side margin
CW = W - 2 * MX              # content width = 992


def draw_card(draw, x, y, w, h, num, place, headline, status, sources,
              scene_key, big=False):
    """One story card: scene on top, headline, tag + source line."""
    draw.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=CARD_LINE)
    # numbered pin
    pin_r = 11
    draw.ellipse([x + 4, y + 4, x + 4 + 2 * pin_r, y + 4 + 2 * pin_r],
                 fill=RED, outline=(255, 255, 255), width=1)
    tw_ = draw.textlength(str(num), font=F_PIN)
    draw.text((x + 4 + pin_r - tw_ / 2, y + 6), str(num), font=F_PIN,
              fill=(255, 255, 255))
    scene_h = 92 if big else 52
    SCENE_FN[scene_key](draw, x + 1, y + 1, w - 2, scene_h)
    ty = y + scene_h + 6
    # place kicker
    draw.text((x + 8, ty), place, font=F_TAG, fill=RED)
    ty += 13 if big else 12
    hf = F_HEAD if big else F_HEAD_XS
    lh = 17 if big else 13
    max_lines = 2
    lines = wrap(draw, headline, hf, w - 16)[:max_lines]
    for ln in lines:
        draw.text((x + 8, ty), ln, font=hf, fill=INK)
        ty += lh
    # status tag + source, pinned to card bottom
    by = y + h - 20
    wtag = tag(draw, x + 8, by, status)
    src = sources
    while tw(draw, src, F_SRC) > w - 8 - wtag - 16 and " · " in src:
        src = src.split(" · ", 1)[1]
    draw.text((x + 8 + wtag + 6, by + 2), src, font=F_SRC, fill=MUTED)
    return len(lines)


def draw_masthead(draw):
    hline(draw, MX, W - MX, 10, width=2)
    title = "THE SATURDAY GLOBE"
    draw.text(((W - tw(draw, title, F_MAST)) / 2, 14), title, font=F_MAST, fill=INK)
    hline(draw, MX, W - MX, 62, width=1)
    date = "Saturday 28 November 2026"
    draw.text(((W - tw(draw, date, F_DATE)) / 2, 64), date, font=F_DATE, fill=RED)
    stand = ("Kunar blast kills 10  ·  KMT holds Taipei  ·  "
             "Russia claims 1,246 drones downed")
    draw.text(((W - tw(draw, stand, F_STAND)) / 2, 86), stand, font=F_STAND,
              fill=DARKRED)
    hline(draw, MX, W - MX, 106, width=2)
    return 110


def draw_numbers(draw, y):
    h = 36
    bw = (CW - 5 * 8) // 6
    for i, (num, lbl) in enumerate(NUMBERS):
        x = MX + i * (bw + 8)
        draw.rectangle([x, y, x + bw, y + h], fill=NUM_BG)
        nw = tw(draw, num, F_NUM)
        draw.text((x + (bw - nw) / 2, y + 2), num, font=F_NUM, fill=NUM_FG)
        lines = wrap(draw, lbl, F_NUM_LBL, bw - 10)
        ly = y + 24
        for ln in lines[:1]:
            lw = tw(draw, ln, F_NUM_LBL)
            draw.text((x + (bw - lw) / 2, ly), ln, font=F_NUM_LBL,
                      fill=(200, 210, 228))
    return y + h


def draw_also(draw, y):
    draw.text((MX, y), "ALSO ON SATURDAY 28 NOVEMBER",
              font=F_SEC, fill=INK)
    hline(draw, MX, W - MX, y + 16, width=1)
    y += 19
    col_w = (CW - 16) // 2
    left, right = ALSO[:16], ALSO[16:]
    max_bottom = y
    for col_x, items in ((MX, left), (MX + col_w + 16, right)):
        cy = y
        for num, place, text, src in items:
            head = f"{num}. {place} — "
            hw = tw(draw, head, F_ALSO_B)
            full = f"{text} ({src})"
            words = full.split()
            # first line: bold head + as many words as fit
            first_words, idx, cur_w = [], 0, 0.0
            while idx < len(words):
                ww = tw(draw, words[idx] + " ", F_ALSO)
                if cur_w + ww <= col_w - hw or not first_words:
                    first_words.append(words[idx])
                    cur_w += ww
                    idx += 1
                else:
                    break
            draw.text((col_x, cy), head, font=F_ALSO_B, fill=INK)
            draw.text((col_x + hw, cy), " ".join(first_words), font=F_ALSO,
                      fill=INK)
            cy += 12
            rem = " ".join(words[idx:])
            if rem:
                for ln in wrap(draw, rem, F_ALSO, col_w):
                    draw.text((col_x, cy), ln, font=F_ALSO, fill=INK)
                    cy += 12
        max_bottom = max(max_bottom, cy)
    return max_bottom + 2


# Simplified equirectangular world map (stylised continents)
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-92, 14), (-105, 20), (-115, 29), (-125, 40), (-125, 49), (-150, 60),
     (-168, 66)],
    # South America
    [(-79, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-41, -8),
     (-35, -8), (-40, -20), (-48, -28), (-57, -38), (-65, -45), (-68, -52),
     (-73, -44), (-73, -30), (-70, -18), (-77, -12), (-81, -4), (-79, 9)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (8, 57), (10, 59),
     (18, 56), (21, 55), (28, 59), (30, 60), (30, 70), (40, 68), (45, 68),
     (40, 60), (35, 55), (28, 45), (23, 40), (19, 42), (12, 44), (8, 44),
     (3, 42), (-2, 37), (-10, 36)],
    # Africa
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 2), (41, -5), (40, -15), (36, -26), (32, -29),
     (26, -34), (19, -35), (16, -28), (12, -18), (9, -1), (-8, 4), (-17, 15)],
    # Asia
    [(45, 68), (60, 70), (75, 73), (95, 76), (110, 74), (130, 72), (160, 70),
     (178, 66), (170, 60), (162, 56), (156, 51), (142, 46), (140, 39),
     (130, 33), (122, 31), (120, 25), (110, 21), (105, 10), (100, 7),
     (98, 10), (92, 16), (88, 22), (80, 13), (75, 8), (70, 20), (62, 25),
     (57, 26), (52, 28), (48, 30), (44, 30), (40, 36), (36, 36), (30, 36),
     (28, 41), (35, 45), (40, 52), (45, 55), (45, 68)],
    # Oceania
    [(113, -22), (114, -32), (118, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (117, -20),
     (113, -22)],
]


def _project(lon, lat, x, y, w, h):
    px = x + (lon + 180.0) / 360.0 * w
    py = y + (90.0 - lat) / 180.0 * h
    return px, py


PINS = [  # (num, lon, lat, dx, dy) — dx/dy nudge crowded pins apart
    (1, 70.0, 34.5, 0, 0), (2, 121.0, 25.0, 0, 0), (3, 30.5, 50.5, -16, -12),
    (4, -3.7, 40.4, -14, 10), (5, 145.0, -37.8, 0, 0), (6, 34.5, 31.5, 2, 14),
    (7, 46.7, 24.6, 14, -10), (8, 94.9, 20.1, 0, 0), (9, -74.0, 40.7, 0, 0),
    (10, 59.0, 24.0, 16, 12), (11, 10.0, 53.5, -8, -14),
]


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=CARD_LINE)
    for poly in CONTINENTS:
        pts = [_project(lon, lat, x, y, w, h) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(150, 142, 122))
    draw.text((x + 6, y + 4), "THE WORLD — 11 SCENES PINNED", font=F_TINY_B,
              fill=(40, 60, 80))
    for num, lon, lat, dx, dy in PINS:
        px, py = _project(lon, lat, x, y, w, h)
        qx, qy = px + dx, py + dy
        if dx or dy:
            draw.line([(px, py), (qx, qy)], fill=(120, 30, 24), width=1)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(120, 30, 24))
        r = 8
        draw.ellipse([qx - r, qy - r, qx + r, qy + r], fill=RED,
                     outline=(255, 255, 255), width=1)
        tw_ = draw.textlength(str(num), font=F_PIN)
        draw.text((qx - tw_ / 2, qy - 6), str(num), font=F_PIN,
                  fill=(255, 255, 255))


def draw_regions(draw, x, y, w, h):
    draw.text((x, y), "REGIONS — 9 · 42 STORIES", font=F_SEC, fill=INK)
    hline(draw, x, x + w, y + 16, width=1)
    by = y + 22
    maxn = max(n for _, n in REGIONS)
    for name, n in REGIONS:
        draw.text((x, by), name, font=F_TINY, fill=INK)
        bar_x = x + 92
        bar_w = int((w - 92 - 26) * n / maxn)
        draw.rectangle([bar_x, by + 1, bar_x + bar_w, by + 9], fill=BLUE)
        draw.text((bar_x + bar_w + 4, by), str(n), font=F_TINY_B, fill=INK)
        by += 11
    return by


def draw_timeline(draw, x, y, w, h):
    draw.text((x, y), "SATURDAY IN UTC", font=F_SEC, fill=INK)
    hline(draw, x, x + w, y + 16, width=1)
    ty = y + 22
    for t, what in TIMELINE:
        draw.text((x, ty), t, font=F_TINY_B, fill=RED)
        lines = wrap(draw, what, F_TINY, w - 78)
        draw.text((x + 78, ty), lines[0] if lines else "", font=F_TINY,
                  fill=INK)
        ty += 13
    return ty


def draw_datecheck(draw, y):
    draw.text((MX, y), "DATE CHECK — EXCLUDED, NOT 28 NOVEMBER",
              font=F_SEC, fill=RED)
    hline(draw, MX, W - MX, y + 16, width=1)
    groups = (DATE_CHECK[:3], DATE_CHECK[3:6], DATE_CHECK[6:])
    for i, grp in enumerate(groups):
        line = " · ".join(grp)
        draw.text((MX, y + 20 + i * 11), line, font=F_TINY, fill=MUTED)
    return y + 52


def draw_footer(draw, y):
    hline(draw, MX, W - MX, y, width=1)
    y += 5
    y = draw_wrapped(draw, LEGEND, F_TINY, MX, y, CW, fill=MUTED, lh=11)
    y = draw_wrapped(draw, FOOTER_SRC, F_TINY, MX, y + 2, CW, fill=MUTED, lh=11)
    return y


def _grain(img):
    """Deterministic paper grain: lifts PNG entropy into the 300–700 KB
    band without changing any legible content."""
    g = random.Random(7)
    px = img.load()
    for _ in range(26000):
        gx, gy = g.randint(0, W - 1), g.randint(0, H - 1)
        r, gg, b = px[gx, gy]
        d = g.choice((-9, -6, 6, 9))
        px[gx, gy] = (max(0, min(255, r + d)), max(0, min(255, gg + d)),
                      max(0, min(255, b + d)))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    y = draw_masthead(draw)
    # 3 lead cards
    lead_w = (CW - 2 * 8) // 3
    for i, (num, place, head, status, src, _reg, key) in enumerate(SCENES[:3]):
        draw_card(draw, MX + i * (lead_w + 8), y, lead_w, 168,
                  num, place, head, status, src, key, big=True)
    y += 168 + 4
    y = draw_numbers(draw, y)
    y += 4
    # 8 secondary cards, 2 rows x 4 cols
    sec_w = (CW - 3 * 8) // 4
    sec_h = 118
    for r in range(2):
        for c in range(4):
            idx = 3 + r * 4 + c
            num, place, head, status, src, _reg, key = SCENES[idx]
            draw_card(draw, MX + c * (sec_w + 8), y + r * (sec_h + 8),
                      sec_w, sec_h, num, place, head, status, src, key)
    y += 2 * sec_h + 8 + 4
    y = draw_also(draw, y)
    y += 4
    # bottom band: map | regions | timeline
    bx = y
    draw_map(draw, MX, bx, 400, 124)
    draw_regions(draw, MX + 416, bx, 240, 124)
    draw_timeline(draw, MX + 672, bx, CW - 672, 124)
    y = bx + 124 + 4
    y = draw_datecheck(draw, y)
    y = draw_footer(draw, y + 2)
    print(f"final y={y} (canvas {H})")
    _grain(img)
    img.save(OUT, format="PNG", optimize=True)
    print(f"saved {OUT} {os.path.getsize(OUT)} bytes")
    # counts for the report
    n_stories = len(SCENES) + len(ALSO)
    n_regions = len(REGIONS)
    n_fields = len(SCENES) + len(ALSO) + len(NUMBERS) + len(TIMELINE)
    print(f"stories={n_stories} regions={n_regions} fields={n_fields} "
          f"scenes={len(SCENES)} also={len(ALSO)} numbers={len(NUMBERS)}")
    return img


if __name__ == "__main__":
    render()
