#!/usr/bin/env python3
"""NEWS-26 b58 — layout V56: DARK THEME #2, hero kolom vertikal atas,
peta strip full-width SEBELUM kartu 2x5, ALSO 3 kolom, timeline + footer.
Canvas 1024x1024, dark navy #0B1B33. Renders entry.png (build-time only)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (11, 27, 51)
PANEL = (18, 41, 74)
PANEL2 = (23, 52, 94)
GOLD = (232, 184, 75)
GOLD_D = (201, 152, 44)
RED = (255, 90, 90)
CREAM = (245, 238, 220)
WHITE = (255, 255, 255)
MUTE = (178, 196, 220)
TEAL = (64, 190, 178)
GREEN = (96, 205, 120)
LINE = (58, 96, 140)

FDIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 32)
F_DATE = font("DejaVuSans-Bold.ttf", 17)
F_DC = font("DejaVuSans.ttf", 13)
F_HERO_H = font("DejaVuSans-Bold.ttf", 20)
F_HERO_D = font("DejaVuSans.ttf", 14)
F_WHY = font("DejaVuSans.ttf", 12)
F_STAT = font("DejaVuSans-Bold.ttf", 13)
F_CARD_H = font("DejaVuSans-Bold.ttf", 14)
F_CARD_D = font("DejaVuSans.ttf", 12)
F_CARD_S = font("DejaVuSans-Bold.ttf", 11)
F_ALSO = font("DejaVuSans.ttf", 11)
F_MAP_L = font("DejaVuSans-Bold.ttf", 11)
F_MAP_H = font("DejaVuSans-Bold.ttf", 13)
F_SEC = font("DejaVuSans-Bold.ttf", 13)
F_TL = font("DejaVuSans.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 11)

FAILS = []
def check(cond, msg):
    if not cond:
        FAILS.append(msg)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            check(cur != "", "wrap: word too wide: " + wd)
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    for ln in lines:
        check("\u2026" not in ln, "ellipsis in: " + ln)
    return lines

def text_w(t, fnt):
    return fnt.getlength(t)

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# ---------------- MASTHEAD ----------------
d.text((16, 6), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=GOLD)
d.text((16, 6), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=GOLD)
# subtitle right-aligned
sub = "NEWS-IMAGE \u2022 $100 TOP-50"
d.text((W - 16 - text_w(sub, F_CARD_S), 20), sub, font=F_CARD_S, fill=MUTE)
date_txt = "Thursday 26 November 2026"
d.text((16, 44), date_txt, font=F_DATE, fill=CREAM)
db = d.textbbox((16, 44), date_txt, font=F_DATE)
div_y = db[3] + 4
check(div_y >= db[3] + 2, "divider crosses date text")
d.line([(16, div_y), (W - 16, div_y)], fill=GOLD, width=2)
dc_y0 = div_y + 4
d.rectangle([8, dc_y0, W - 8, dc_y0 + 30], fill=PANEL2)
dc1 = "DATE CHECK: COP31 failed 22 Nov \u00b7 Shenzhou-24 flew 25 Nov \u00b7 Cairo tanker, 31 dead, 25 Nov \u2014 NOT 26 Nov stories."
dc2 = "UK energy +26% on 25 Nov \u00b7 Australia\u2013Solomon pact 25 Nov \u00b7 Huawei guilty verdict 24 Nov \u2014 excluded above."
for i, ln in enumerate((dc1, dc2)):
    check(text_w(ln, F_DC) <= W - 32, "datecheck line too wide: " + ln[:40])
    d.text((16, dc_y0 + 2 + i * 14), ln, font=F_DC, fill=CREAM)
mast_end = dc_y0 + 30

# ---------------- HERO ART ----------------
def art_macys(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 34, 66))
    for bx, bh in [(0, 62), (52, 84), (110, 58), (168, 92), (226, 66), (282, 80)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 46, y + h], fill=(10, 24, 46))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            d.rectangle([x + bx + 8, wy, x + bx + 16, wy + 7], fill=GOLD_D)
            d.rectangle([x + bx + 26, wy, x + bx + 34, wy + 7], fill=GOLD_D)
    d.ellipse([x + 96, y + 8, x + 232, y + 78], fill=GOLD)
    d.ellipse([x + 128, y + 20, x + 200, y + 66], fill=(244, 206, 110))
    d.rectangle([x + 158, y + 78, x + 166, y + 104], fill=GOLD_D)
    d.rectangle([x + 96, y + 78, x + 104, y + 104], fill=GOLD_D)
    d.rectangle([x + 220, y + 78, x + 228, y + 104], fill=GOLD_D)
    for rx in range(x + 8, x + w - 8, 26):
        d.line([(rx, y + 6), (rx - 8, y + 30)], fill=(90, 130, 180), width=1)
    d.text((x + 10, y + h - 24), "100TH PARADE", font=F_CARD_S, fill=WHITE)

def art_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 30, 52))
    d.rectangle([x, y + 78, x + w, y + h], fill=(14, 58, 78))
    d.rectangle([x + 40, y + 62, x + 288, y + 92], fill=(40, 44, 52))
    d.rectangle([x + 40, y + 52, x + 110, y + 62], fill=(52, 58, 68))
    d.rectangle([x + 200, y + 44, x + 224, y + 62], fill=(52, 58, 68))
    for fx, fh in [(150, 34), (168, 46), (188, 30)]:
        d.polygon([(x + fx, y + 52), (x + fx + 12, y + 52 - fh),
                   (x + fx + 24, y + 52)], fill=(255, 120, 40))
    d.polygon([(x + 162, y + 52), (x + 174, y + 14), (x + 186, y + 52)],
              fill=(255, 200, 60))
    for mx, my in [(20, 108), (300, 112), (262, 118)]:
        d.ellipse([x + mx - 7, y + my - 7, x + mx + 7, y + my + 7], fill=(30, 34, 40))
        d.ellipse([x + mx - 3, y + my - 3, x + mx + 3, y + my + 3], fill=RED)
    d.text((x + 10, y + h - 24), "STRAIT OF HORMUZ", font=F_CARD_S, fill=WHITE)

def art_tariff(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 34, 66))
    bars = [28, 42, 36, 54, 48, 66, 78]
    for i, bh in enumerate(bars):
        bx = x + 18 + i * 42
        col = GREEN if i >= 4 else GOLD
        d.rectangle([bx, y + h - 18 - bh, bx + 28, y + h - 18], fill=col)
    d.line([(x + 18, y + h - 18 - 78), (x + 300, y + h - 18 - 88)],
           fill=WHITE, width=3)
    d.polygon([(x + 300, y + h - 106), (x + 300, y + h - 88),
               (x + 282, y + h - 88)], fill=WHITE)
    d.text((x + 10, y + 6), "MARKETS REBOUND", font=F_CARD_S, fill=WHITE)

HEROES = [
    ("[C]", "Macy's 100th parade postponed by storm",
     "First weather delay ever; rescheduled Sat 28 Nov, 08:30 ET as 60 mph gusts hit NYC.",
     "A century-old ritual yields to weather, leaving Thanksgiving bare.",
     "100TH \u00b7 GUSTS 60 MPH", art_macys),
    ("[CL]", "IRGC claims 2 tankers hit by mines",
     "Supertanker carrying 2M barrels said ablaze off Khasab; UKMTO logs a separate blast 50 nm west of Dubai.",
     "The unverified claim still lifted oil and widened the war to Hormuz.",
     "2M BARRELS \u00b7 BRENT $93.8", art_hormuz),
    ("[C]", "Markets rebound as tariff salvo lands soft",
     "STOXX +1.6%, MSCI +0.4% as new levies on 14 partners will not stack atop July duties.",
     "Investors read the detail, not the headline, and priced a modest hit.",
     "14 PARTNERS \u00b7 CHINA 20%", art_tariff),
]

hero_y0 = mast_end + 8
hero_h = 300
col_w = 328
for ci, (tag, head, deck, why, stat, art) in enumerate(HEROES):
    cx = 8 + ci * (col_w + 8)
    d.rectangle([cx, hero_y0, cx + col_w, hero_y0 + hero_h], fill=PANEL)
    d.rectangle([cx, hero_y0, cx + col_w, hero_y0 + 4], fill=GOLD)
    art(cx + 4, hero_y0 + 8, col_w - 8, 110)
    hy = hero_y0 + 126
    d.text((cx + 10, hy), tag, font=F_STAT, fill=RED if tag == "[CL]" else TEAL)
    hl = wrap(head, F_HERO_H, col_w - 20)
    check(len(hl) <= 2, "hero headline >2 lines: " + head)
    for i, ln in enumerate(hl):
        d.text((cx + 10, hy + 18 + i * 20), ln, font=F_HERO_H, fill=WHITE)
    dy = hy + 18 + len(hl) * 20 + 4
    dl = wrap(deck, F_HERO_D, col_w - 20)
    check(len(dl) <= 3, "hero deck >3 lines: " + deck[:40])
    for i, ln in enumerate(dl):
        d.text((cx + 10, dy + i * 16), ln, font=F_HERO_D, fill=CREAM)
    wy = dy + len(dl) * 16 + 3
    wl = wrap("WHY IT MATTERS: " + why, F_WHY, col_w - 20)
    check(len(wl) <= 2, "hero WHY >2 lines")
    check(why.endswith("."), "WHY must end with period")
    for i, ln in enumerate(wl):
        d.text((cx + 10, wy + i * 14), ln, font=F_WHY, fill=MUTE)
    why_end = wy + len(wl) * 14
    sy = hero_y0 + hero_h - 24
    check(sy - why_end >= 6, "WHY->stat gap <6px in hero %d" % ci)
    d.line([(cx + 10, sy - 6), (cx + col_w - 10, sy - 6)], fill=LINE, width=1)
    d.text((cx + 10, sy), stat, font=F_STAT, fill=GOLD)

# ---------------- MAP STRIP (full-width, BEFORE cards) ----------------
map_y0 = hero_y0 + hero_h + 8
map_h = 150
map_x0, map_x1 = 8, W - 8
d.rectangle([map_x0, map_y0, map_x1, map_y0 + map_h], fill=(14, 36, 64))
LAND = [
    [(40, 470), (120, 450), (220, 445), (300, 460), (290, 510), (200, 540),
     (120, 530), (50, 505)],
    [(300, 520), (340, 515), (360, 560), (330, 562), (300, 545)],
    [(460, 455), (560, 450), (580, 480), (520, 495), (470, 485)],
    [(470, 500), (560, 495), (600, 530), (560, 562), (490, 560), (465, 530)],
    [(590, 450), (900, 445), (950, 500), (880, 545), (700, 550), (600, 510)],
    [(850, 535), (920, 530), (930, 555), (860, 560)],
    # Arabian peninsula (stylised blob was missing: Riyadh/Hormuz/Gaza pins
    # floated in the sea gap between the Europe/Asia/Africa blobs)
    [(560, 482), (615, 472), (645, 490), (632, 525), (592, 530), (560, 512)],
]
for poly in LAND:
    d.polygon(poly, fill=(27, 58, 95), outline=(58, 96, 140))
# header band drawn AFTER land polygons, on solid band
d.rectangle([map_x0, map_y0, map_x1, map_y0 + 24], fill=PANEL2)
d.text((16, map_y0 + 5), "WORLD MAP \u2014 12 REGIONS PINNED", font=F_MAP_H,
       fill=GOLD)
d.text((W - 16 - text_w("DOTS = STORY LOCATIONS", F_CARD_S), map_y0 + 7),
       "DOTS = STORY LOCATIONS", font=F_CARD_S, fill=MUTE)

def project(lon, lat):
    """Real lon/lat -> map-strip pixels. Equirectangular fit to the stylised
    land blobs: lon -170..180 spans x 40..950, lat 75..-60 spans y 445..565
    (below the header band). Every pin below is a true geographic coordinate,
    never a hand-placed pixel."""
    return (40 + (lon + 170) * 2.55, 445 + (75 - lat) * 1.25)

# (label, lon, lat) — each pin maps to a story told in the image (asserted
# at the end of the file via PIN_STORIES). BEIJING removed: no Beijing story
# exists anywhere in the image; CARTAGENA replaces it (hostages freed, ALSO).
PINS = [
    ("NEW YORK", -74.0, 40.7), ("LONDON", -0.1, 51.5),
    ("BERLIN", 13.4, 52.5), ("KYIV", 30.5, 50.4),
    ("MOSCOW", 37.6, 55.7), ("GAZA", 34.5, 31.5),
    ("RIYADH", 46.7, 24.7), ("HORMUZ", 56.5, 26.5),
    ("CARTAGENA", -75.5, 10.4), ("BANGKOK", 100.5, 13.8),
    ("BOGOR", 106.8, -6.6), ("PYONGYANG", 126.0, 39.0),
]
PIN_XY = [(name, ) + project(lon, lat) for name, lon, lat in PINS]
for _n, _x, _y in PIN_XY:
    check(map_x0 <= _x <= map_x1 and map_y0 + 24 <= _y <= map_y0 + map_h,
          "pin outside map strip: " + _n)

def _box_dist(px, py, box):
    cx = min(max(px, box[0]), box[2])
    cy = min(max(py, box[1]), box[3])
    return ((px - cx) ** 2 + (py - cy) ** 2) ** 0.5

def _boxes_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or
                a[3] <= b[1] or b[3] <= a[1])

# Greedy label placement: try right/left/above/below/diagonals at several
# gaps; a candidate must stay inside the map area, not overlap any placed
# label box, and keep EVERY dot >= GAP px away (dot r=8 -> >=10px edge gap;
# task requires >=9px). GAP=18 also fixes the old KYIV dot, which sat 6px
# from BERLIN's label box because only the OWN box was ever checked.
GAP = 18
MAP_BOX = (map_x0, map_y0 + 24, map_x1, map_y0 + map_h)
label_boxes = []
for name, px, py in PIN_XY:
    lw = F_MAP_L.getlength(name)
    w, h = lw + 6, 16
    cands = []
    for off in (18, 30, 45, 60, 75, 90):
        cands.append((px + off, py - 8, px + off + w, py + 8))        # right
        cands.append((px - off - w, py - 8, px - off, py + 8))        # left
    for off in (18, 30, 45):
        cands.append((px - w / 2, py - off - h, px + w / 2, py - off))  # above
        cands.append((px - w / 2, py + off, px + w / 2, py + off + h))  # below
    for off in (18, 30):
        cands.append((px - off - w, py - off - h, px - off, py - off))  # above-left
        cands.append((px + off, py - off - h, px + off + w, py - off))  # above-right
        cands.append((px - off - w, py + off, px - off, py + off + h))  # below-left
        cands.append((px + off, py + off, px + off + w, py + off + h))  # below-right
    placed = None
    for box in cands:
        if not (MAP_BOX[0] <= box[0] and box[2] <= MAP_BOX[2] and
                MAP_BOX[1] <= box[1] and box[3] <= MAP_BOX[3]):
            continue
        if any(_boxes_overlap(box, b2) for _, b2 in label_boxes):
            continue
        if any(_box_dist(qx, qy, box) < GAP for _, qx, qy in PIN_XY):
            continue
        placed = box
        break
    check(placed is not None, "no label placement for " + name)
    if placed is not None:
        label_boxes.append((name, placed))
for i in range(len(PIN_XY)):
    for j in range(i + 1, len(PIN_XY)):
        (n1, x1, y1), (n2, x2, y2) = PIN_XY[i], PIN_XY[j]
        dd = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
        check(dd >= 18, "pins too close: %s-%s %.1f" % (n1, n2, dd))
for i, (name, box) in enumerate(label_boxes):
    for j, (n2, b2) in enumerate(label_boxes):
        if i != j:
            check(not _boxes_overlap(box, b2),
                  "label boxes overlap: %s vs %s" % (name, n2))
    for qn, qx, qy in PIN_XY:
        check(_box_dist(qx, qy, box) >= GAP,
              "dot %s too close to label %s: %.1f" % (qn, name,
                                                      _box_dist(qx, qy, box)))
for name, px, py in PIN_XY:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
              outline=(255, 200, 200))
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=WHITE)
for (name, box), (_, px, py) in zip(label_boxes, PIN_XY):
    d.rectangle(box, fill=PANEL2, outline=GOLD)
    d.text((box[0] + 3, box[1] + 2), name, font=F_MAP_L, fill=CREAM)
# pixel scans: 0 red pixels inside any label box, and 0 red pixels within
# 9px of any label box (the >=9px dot clearance, verified on pixels, not
# just geometry — dot fill is RED, outline is pale pink, centre is white)
pxmap = img.load()
for name, box in label_boxes:
    for sx in range(int(box[0]), int(box[2])):
        for sy in range(int(box[1]), int(box[3])):
            check(pxmap[sx, sy] != RED, "red pixel inside label " + name)
    for sx in range(int(box[0]) - 9, int(box[2]) + 9):
        for sy in range(int(box[1]) - 9, int(box[3]) + 9):
            if 0 <= sx < W and 0 <= sy < H:
                if not (box[0] <= sx < box[2] and box[1] <= sy < box[3]):
                    check(pxmap[sx, sy] != RED,
                          "red pixel within 9px of label " + name)
map_end = map_y0 + map_h

# ---------------- CARDS 2x5 ----------------
F_CH = font("DejaVuSans-Bold.ttf", 13)
F_CD = font("DejaVuSans.ttf", 11)
CARDS = [
    ("[C]", "Ballistic strike hits Kyiv mall",
     "Desnianskyi mall struck amid 113 drones; 7 hurt overnight.",
     "7 HURT \u00b7 113 DRONES"),
    ("[C]", "Israel kills Hamas education chief",
     "Abu Nada and wife killed in Deir al-Balah; 9 dead, 3rd night.",
     "9 KILLED"),
    ("[C]", "Flooded illegal gold mine: 13 dead",
     "13 missing ~100 m underground after heavy rain.",
     "13 DEAD \u00b7 13 MISSING"),
    ("[R]", "Judge urges dropping bribery charge",
     "Court urges dropping Case 4000, the sole bribery count.",
     "CASE 4000"),
    ("[R]", "Kim tours nuclear plant, urges tactical arms",
     "KCNA: Kim pushes wider use of tactical nuclear weapons.",
     "TACTICAL PUSH"),
    ("[CL]", "FCC clears 1M orbital data satellites",
     "Approved 25 Nov: first US nod for orbital data centres.",
     "1M SATELLITES"),
    ("[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS data show.",
     "77,000 \u00b7 SINCE 1997"),
    ("[R]", "Russia approves record military budget",
     "Defence spending hits a post-Soviet record in wartime.",
     "RECORD BUDGET"),
    ("[C]", "Bangkok oil depot blast injures 7",
     "Explosion triggers evacuation alert; fire out in ~30 minutes.",
     "7 HURT"),
    ("[C]", "Germany arrests 2 over synagogue plot",
     "2 Iraqis held in Cologne, Heidelberg over March plot.",
     "2 ARRESTED"),
]
card_y0 = map_end + 8
card_h = 100
card_w = 195
for ci, (tag, head, deck, stat) in enumerate(CARDS):
    r, c = divmod(ci, 5)
    cx = 8 + c * (card_w + 8)
    cy = card_y0 + r * (card_h + 8)
    d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=PANEL)
    d.rectangle([cx, cy, cx + card_w, cy + 3], fill=TEAL if tag == "[C]" else GOLD)
    d.text((cx + 8, cy + 7), tag, font=F_CARD_S,
           fill=TEAL if tag == "[C]" else GOLD)
    hl = wrap(head, F_CH, card_w - 16)
    check(1 <= len(hl) <= 2, "card headline lines: " + head)
    for i, ln in enumerate(hl):
        d.text((cx + 8, cy + 22 + i * 15), ln, font=F_CH, fill=WHITE)
    dl = wrap(deck, F_CD, card_w - 16)
    check(1 <= len(dl) <= 2, "card deck lines: " + deck[:40])
    for i, ln in enumerate(dl):
        d.text((cx + 8, cy + 54 + i * 13), ln, font=F_CD, fill=CREAM)
    d.text((cx + 8, cy + 84), stat, font=F_CARD_S, fill=GOLD)
cards_end = card_y0 + 2 * card_h + 8

# ---------------- ALSO (37 items, 3 columns) ----------------
ALSO = [
    "Savasleyka hit; 5 jets damaged (3 MiG-31, 2 Su-34) [R]",
    "Bashkortostan pump station ablaze, ~1,300 km away [R]",
    "Kharkiv: couple aged 37 and 38 killed in flat strike [C]",
    "Kryvyi Rih: 18 hurt in strikes [C]",
    "Cargo ship near Odesa said hit [R]",
    "UN rights chief Turk warns of atrocity risk in Gaza [C]",
    "Eisenkot seals first Israel coalition deal [R]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to airbases [R]",
    "Norse Atlantic halts all flights; bankruptcy warning [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146M over harmful posts [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [C]",
    "Kushner calls Putin \u201cgrandmaster of politics\u201d [C]",
    "Estonia decides to close border [C]",
    "Copernicus: longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94B [C]",
    "Gold $3,572/oz, down 8% in a month [C]",
    "Nvidia shares \u22123.91% to $149.30 [C]",
    "Philadelphia's parade, oldest in US, cancelled [C]",
    "Mamdani to miss Saturday parade after foot surgery [R]",
    "NBC airs 2025 parade Thu; 2026 parade live Sat [C]",
    "Balloons inflated Wed, then deflated; no re-inflation [C]",
    "Saudi downs 2 missiles toward Riyadh \u2014 25 Nov [CL]",
    "Ras Tanura: 4 drones downed at refinery \u2014 25 Nov [CL]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "WTI $83.32, +0.2% Thursday [C]",
    "Dollar flat at 103.71 [C]",
    "S&P futures +0.5%; Wall Street shut for Thanksgiving [C]",
    "Cartagena hostages freed; 76 released \u2014 25 Nov [CL]",
    "Nvidia $2.3T below its October peak [C]",
    "S&P 500 \u22120.25%, Nasdaq \u22120.62% on Wednesday [C]",
    "Dow +0.33% on Wednesday [C]",
    "Balloon rule: grounded if sustained wind tops 23 mph [C]",
    "Brent closed Wednesday +3.5% at $94.61 [C]",
]
check(len(ALSO) == 37, "ALSO count %d != 37" % len(ALSO))
check(len(HEROES) + len(CARDS) + len(ALSO) == 50, "total stories != 50")
# NOTE: string-level checks (Ras Tanura, DATE CHECK exclusions, Starmind
# duplicate, hero-stat repeats) run at the end of the file against
# RENDERED_TEXT, which covers every string drawn on the image, because
# tl/leg/foot are only defined in the TIMELINE + FOOTER section below.
for hs in ("60 MPH", "2M BARRELS", "14 PARTNERS", "CHINA 20%", "$93.8",
           "100TH"):
    check(hs not in " ".join(ALSO), "hero stat repeated in ALSO: " + hs)

also_y0 = cards_end + 24
d.text((16, cards_end + 6), "ALSO \u2014 37 MORE STORIES FROM 26 NOVEMBER",
       font=F_SEC, fill=GOLD)
col_w_also = 326
for ci, item in enumerate(ALSO):
    col, row = divmod(ci, 13)
    ax = 16 + col * (col_w_also + 8)
    ay = also_y0 + row * 11
    check(text_w("\u2022 " + item, F_ALSO) <= col_w_also,
          "ALSO too wide: " + item[:50])
    check("\u2026" not in item, "ellipsis in ALSO")
    d.text((ax, ay), "\u2022 " + item, font=F_ALSO, fill=CREAM)
also_end = also_y0 + 13 * 11

# ---------------- TIMELINE + FOOTER ----------------
tl_y = also_end + 6
d.rectangle([8, tl_y, W - 8, tl_y + 20], fill=PANEL2)
tl = ("26 NOV \u2014 OVERNIGHT Kyiv strikes  \u2192  MORNING UK migration data  "
      "\u2192  MIDDAY Markets rebound  \u2192  EVENING IRGC mine claim  "
      "\u2192  NIGHT Gaza strikes")
check(text_w(tl, F_TL) <= W - 32, "timeline too wide")
d.text((16, tl_y + 3), tl, font=F_TL, fill=CREAM)
leg = "[C] CONFIRMED  \u00b7  [R] REPORTED  \u00b7  [CL] CLAIM / 25 NOV EVENT"
check(text_w(leg, F_FOOT) <= W - 32, "legend too wide")
d.text((16, tl_y + 26), leg, font=F_FOOT, fill=CREAM)
foot = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS "
        "\u00b7 KCNA  \u2014  50 stories \u00b7 12+ regions  \u2014  Compiled 27 Nov 2026")
check(text_w(foot, F_FOOT) <= W - 32, "footer too wide")
d.text((16, tl_y + 40), foot, font=F_FOOT, fill=MUTE)
check(tl_y + 40 + 14 <= H, "content overflows canvas")

# ---------------- FULL-TEXT ASSERTS (run last: every drawn string) -------
# RENDERED_TEXT covers every string on the image (DATE CHECK, heroes incl.
# art labels, cards, ALSO, timeline, legend, footer, pin labels). The old
# all_text covered heroes+cards+ALSO only, which is why "Ras Tanura" x2
# (DATE CHECK + ALSO) slipped past the <=1 check.
RENDERED_TEXT = " ".join(
    [dc1, dc2]
    + [h[0] + " " + h[1] + " " + h[2] + " " + h[3] + " " + h[4] for h in HEROES]
    + ["100TH PARADE", "STRAIT OF HORMUZ", "MARKETS REBOUND"]
    + [c[0] + " " + c[1] + " " + c[2] + " " + c[3] for c in CARDS]
    + ALSO + [tl, leg, foot]
    + [name for name, _, _ in PINS])
check("third senior Hamas official" not in RENDERED_TEXT.lower(),
      "banned Gaza phrase present")
check("Bangchak" not in RENDERED_TEXT, "Bangchak used")
check(RENDERED_TEXT.count("Ras Tanura") == 1,
      "Ras Tanura must appear exactly 1x (ALSO only)")
check("Tariffs announced" not in RENDERED_TEXT,
      "DATE CHECK names tariffs, but the tariff story IS in the image (hero 3)")
for _ex in ("COP31", "Shenzhou", "Cairo", "UK energy", "Australia",
            "Solomon", "Huawei"):
    check(RENDERED_TEXT.count(_ex) == 1,
          "excluded DATE CHECK item must appear exactly 1x: " + _ex)
check(RENDERED_TEXT.count("Savasleyka") == 1, "Savasleyka must be ALSO-only")
_card6_text = " ".join(CARDS[5])
check(RENDERED_TEXT.count("orbital data") == _card6_text.count("orbital data"),
      "orbital-data/FCC approval told outside card 6")
check("Starmind" not in RENDERED_TEXT,
      "Starmind ALSO item removed: FCC approval is card 6, no second telling")
check("\u201cgrandmaster of politics\u201d" in RENDERED_TEXT, "Kushner quote missing")
# every map pin must map to a story actually told in the image
PIN_STORIES = {"NEW YORK": "NYC", "LONDON": "UK net migration",
               "BERLIN": "Germany arrests", "KYIV": "Kyiv mall",
               "MOSCOW": "Russia approves", "GAZA": "Gaza",
               "RIYADH": "Riyadh", "HORMUZ": "Hormuz",
               "CARTAGENA": "Cartagena hostages", "BANGKOK": "Bangkok oil depot",
               "BOGOR": "gold mine", "PYONGYANG": "Kim tours"}
for _pin, _kw in PIN_STORIES.items():
    check(_kw.lower() in RENDERED_TEXT.lower(),
          "pin %s has no story in image" % _pin)

img.save(OUT, optimize=True)
import hashlib
raw = open(OUT, "rb").read()
print("saved", OUT, len(raw), "bytes",
      "sha256", hashlib.sha256(raw).hexdigest())
print("size", img.size)
if FAILS:
    print("ASSERT FAILURES (%d):" % len(FAILS))
    for f in FAILS:
        print(" -", f)
    raise SystemExit(1)
print("ALL ASSERTS PASS")
