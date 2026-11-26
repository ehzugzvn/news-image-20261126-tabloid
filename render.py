#!/usr/bin/env python3
"""TABLOID — news-image-20261126. Renders entry.png (1024x1024).
Bold tabloid, legibility-first. All facts from STORIES.md (verified v2).
38 stories: 4 leads + 10 tier-2 + 24 briefs."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
def font(name, size):
    for p in (os.path.join(BASE, name), os.path.join(BASE, "fonts", name)):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()
B = lambda s: font("LiberationSans-Bold.ttf", s)
R = lambda s: font("LiberationSans-Regular.ttf", s)
SB = lambda s: font("LiberationSerif-Bold.ttf", s)

RED = (217, 4, 41); BLACK = (12, 12, 12); WHITE = (255, 255, 255)
NAVY = (11, 31, 58); SKY = (176, 208, 228); SKY2 = (140, 180, 205)
YEL = (255, 195, 0); GREY = (240, 240, 238); DGREY = (90, 90, 90)
ORANGE = (230, 90, 0); TEAL = (0, 120, 110)

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img, "RGBA")

def text(x, y, s, f, fill=BLACK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)
def fit(s, f, maxw):
    # truncate with ellipsis to fit maxw
    if d.textlength(s, font=f) <= maxw:
        return s
    while s and d.textlength(s + "...", font=f) > maxw:
        s = s[:-1]
    return s + "..."
def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

# ---------- MASTHEAD: date is the LARGEST text on the page ----------
d.rectangle([0, 0, W, 10], fill=RED)
text(512, 14, "THURSDAY 26 NOVEMBER 2026", B(52), anchor="ma")
text(512, 72, "THE WORLD IN ONE PAGE", B(17), fill=RED, anchor="ma")
d.rectangle([0, 98, W, 122], fill=BLACK)
text(512, 101, "38 STORIES  \u00b7  EVERY ONE FROM THIS THURSDAY", B(16), fill=WHITE, anchor="ma")

# ---------- HERO: Macy's storm lead (y 122-368) ----------
hy0, hy1 = 122, 368
d.rectangle([0, hy0, W, hy1], fill=SKY)
for i in range(6):  # sky bands
    d.rectangle([0, hy0 + i * 8, W, hy0 + i * 8 + 4], fill=SKY2 if i % 2 == 0 else SKY)
# Manhattan skyline (dark navy, lit windows)
import random
random.seed(26)
bx = 0
while bx < W:
    bw = random.randint(52, 96); bh = random.randint(70, 150)
    d.rectangle([bx, hy1 - 118 - bh + 118, bx + bw, hy1 - 40], fill=NAVY)
    for wy in range(hy1 - bh + 8, hy1 - 48, 16):
        for wx in range(bx + 8, bx + bw - 8, 16):
            if random.random() < 0.45:
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=YEL)
    bx += bw + 4
# rain streaks
for i in range(90):
    x = random.randint(0, W); y = random.randint(hy0, hy1 - 60)
    d.line([(x, y), (x - 8, y + 22)], fill=(255, 255, 255), width=2)
# deflating balloons: big tilted ellipses + strings + sagging shape
def balloon(cx, cy, rx, ry, col, tilt):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=BLACK, width=3)
    d.line([(cx, cy + ry), (cx + tilt, cy + ry + 46)], fill=BLACK, width=3)
    d.ellipse([cx - 14, cy + ry + 40, cx + 14, cy + ry + 52], fill=col, outline=BLACK, width=2)
balloon(170, 180, 78, 50, RED, -30)
balloon(420, 165, 68, 46, YEL, 25)
balloon(660, 185, 72, 48, (0, 90, 180), -20)
balloon(870, 170, 62, 42, (0, 150, 80), 30)
# wind gusts arrows
for (x, y) in [(60, 140), (330, 130), (560, 145), (800, 135)]:
    d.line([(x, y), (x + 70, y + 6)], fill=WHITE, width=5)
    d.polygon([(x + 70, y - 4), (x + 86, y + 6), (x + 70, y + 16)], fill=WHITE)
# headline band over hero bottom
d.rectangle([0, hy1 - 82, W, hy1], fill=BLACK)
text(16, hy1 - 80, "PARADE POSTPONED", B(46), fill=WHITE)
text(16, hy1 - 32, "FIRST TIME IN 100 YEARS  \u00b7  100th parade moved to Sat 28 Nov, 08:30 ET \u2014 gusts to 60 mph",
     B(15), fill=YEL)
d.rectangle([W - 250, hy0 + 8, W - 12, hy0 + 36], fill=RED)
text(W - 131, hy0 + 12, "LEAD 1 \u00b7 NEW YORK", B(14), fill=WHITE, anchor="ma")

# ---------- LEADS ROW (y 368-548): 3 panels ----------
ly0, ly1 = 368, 548
pw, gap = 330, 8
panels = [16, 16 + pw + gap, 16 + 2 * (pw + gap)]
# Panel A: tariffs — bar chart
x0 = panels[0]
d.rectangle([x0, ly0, x0 + pw, ly1], fill=GREY, outline=BLACK, width=2)
text(x0 + 12, ly0 + 8, "LEAD 2 \u00b7 TARIFFS", B(13), fill=RED)
bars = [("CHINA", 20, RED), ("INDIA", 25, BLACK), ("EU", 15, NAVY), ("VIETNAM", 20, TEAL)]
bx0, byb = x0 + 14, ly1 - 16
for i, (lab, v, col) in enumerate(bars):
    x = bx0 + i * 78
    hgt = int(v * 1.1)
    d.rectangle([x, byb - hgt, x + 52, byb], fill=col)
    text(x + 26, byb - hgt + 2, f"{v}%", B(12), fill=WHITE, anchor="ma")
    text(x + 26, byb + 2, lab, B(10), anchor="ma")
text(x0 + 12, ly0 + 30, "TARIFFS HIT", B(28))
text(x0 + 12, ly0 + 60, "14 ECONOMIES", B(28), fill=RED)
text(x0 + 12, ly0 + 92, "USTR Section 301 plan \u2014 hearings 25 Jan;", R(12))
text(x0 + 12, ly0 + 107, "effect from February. CONFIRMED \u2014 USTR", R(12))
# Panel B: Houthis / Gulf — schematic map
x0 = panels[1]
d.rectangle([x0, ly0, x0 + pw, ly1], fill=(200, 225, 240), outline=BLACK, width=2)
text(x0 + 12, ly0 + 8, "LEAD 3 \u00b7 THE GULF", B(13), fill=RED)
d.polygon([(x0 + 40, ly0 + 136), (x0 + 150, ly0 + 130), (x0 + 200, ly0 + 162), (x0 + 120, ly0 + 174), (x0 + 50, ly0 + 164)], fill=(230, 220, 180), outline=BLACK, width=2)
d.polygon([(x0 + 210, ly0 + 140), (x0 + 300, ly0 + 134), (x0 + 310, ly0 + 170), (x0 + 230, ly0 + 174)], fill=(210, 200, 160), outline=BLACK, width=2)
for (px, py, n) in [(x0 + 110, ly0 + 154, "1"), (x0 + 250, ly0 + 156, "2"), (x0 + 180, ly0 + 140, "3")]:
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=WHITE, width=2)
    text(px, py - 8, n, B(13), fill=WHITE, anchor="ma")
text(x0 + 12, ly0 + 30, "OIL JUMPS", B(28))
text(x0 + 12, ly0 + 60, "AS GULF BURNS", B(22))
text(x0 + 12, ly0 + 88, "Houthis claim Ras Tanura + Riyadh hits;", R(12))
text(x0 + 12, ly0 + 103, "2 tankers mined in Hormuz. REPORTED", R(12))
text(x0 + 12, ly0 + 117, "\u2014 Houthi / IRGC claims; Reuters", R(11), fill=DGREY)
# Panel C: Cairo fire — flames
x0 = panels[2]
d.rectangle([x0, ly0, x0 + pw, ly1], fill=(30, 20, 16), outline=BLACK, width=2)
text(x0 + 12, ly0 + 8, "LEAD 4 \u00b7 CAIRO", B(13), fill=YEL)
for (fx, fy, fr) in [(x0 + 60, ly1 - 6, 24), (x0 + 140, ly1 - 6, 28), (x0 + 230, ly1 - 6, 25), (x0 + 290, ly1 - 6, 18)]:
    d.polygon([(fx - fr, fy), (fx, fy - fr * 1.1), (fx + fr, fy), (fx + fr // 2, fy - fr // 2), (fx - fr // 2, fy - fr // 2)], fill=ORANGE)
    d.polygon([(fx - fr // 2, fy), (fx, fy - fr * 0.8), (fx + fr // 2, fy)], fill=YEL)
text(x0 + 12, ly0 + 30, "31 KILLED", B(32), fill=WHITE)
text(x0 + 12, ly0 + 66, "IN TANKER FIRE", B(24), fill=YEL)
text(x0 + 12, ly0 + 96, "Ring-road tanker overturned Wed eve;", R(12), fill=WHITE)
text(x0 + 12, ly0 + 111, "21 hurt; road reopened Thu. CONFIRMED", R(12), fill=WHITE)
text(x0 + 12, ly0 + 126, "\u2014 Egypt health ministry", R(11), fill=(200, 200, 200))

# ---------- DAY IN NUMBERS (y 548-592) ----------
d.rectangle([0, 548, W, 592], fill=YEL)
nums = [("100", "MACY'S PARADE"), ("31", "CAIRO DEAD"), ("14", "TARIFF ECONOMIES"),
        ("60 mph", "NY GUSTS"), ("\u20ac45B", "EU UKRAINE LOAN"), ("168", "TAI PO, 1 YR ON")]
nx = 16
for v, lab in nums:
    text(nx, 552, v, B(22))
    text(nx, 576, lab, B(10), fill=DGREY)
    nx += 172

# ---------- TIER-2 (y 592-752): 10 items, 2 cols x 5 rows, pictogram + headline ONLY ----------
tier2 = [
    ("UA", "Ukraine hits Savasleyka: 3 MiG-31 + 2 Su-34 hit", "REPORTED", "Ukraine General Staff"),
    ("NK", "Kim: widen tactical nuclear deployment", "OFFICIAL", "KCNA"),
    ("EU", "EU clash over \u20ac45B loan + \u20ac1.582T budget", "REPORTED", "Reuters"),
    ("IN", "India marks 18 years since 26/11 Mumbai attacks", "CONFIRMED", "26 Nov 2008"),
    ("ID", "Bogor mine flood: 13 dead, 13 trapped", "REPORTED", "Reuters"),
    ("IL", "Judges doubt Netanyahu bribery charge", "REPORTED", "Jerusalem District Court"),
    ("AI", "AI sell-off: Nasdaq 100 briefly hits bear market", "REPORTED", "Markets, Wed"),
    ("CH", "N. Korea expels Swiss diplomat in sanctions row", "REPORTED", "KCNA"),
    ("SP", "FCC clears SpaceX 1M Starmind satellites", "REPORTED", "FCC"),
    ("NV", "Huang back at Nvidia; US: no evidence of spying", "REPORTED", "WSJ"),
]
text(16, 596, "THE DAY'S OTHER BIG STORIES", B(15))
# legend: wide black box, text fits inside
d.rectangle([640, 596, 1008, 612], fill=BLACK)
text(824, 597, "HOW SURE: CONFIRMED / OFFICIAL / REPORTED", B(9), fill=WHITE, anchor="ma")
ty = 618
for i, (code, head, tag, src) in enumerate(tier2):
    col = i % 2; row = i // 2
    x = 16 + col * 504; y = ty + row * 27
    d.ellipse([x, y, x + 22, y + 22], fill=RED if tag == "CONFIRMED" else (NAVY if tag == "OFFICIAL" else BLACK))
    text(x + 11, y + 4, code, B(9), fill=WHITE, anchor="ma")
    hh = fit(head, B(14), 330)
    text(x + 28, y + 3, hh, B(14))
    tagc = RED if tag == "CONFIRMED" else (NAVY if tag == "OFFICIAL" else DGREY)
    text(x + 366, y + 5, tag, B(10), fill=tagc)
    text(x + 28, y + 3, "", B(14))  # no-op keeps layout explicit
    # source in tiny type under tag column is omitted for legibility; source folded into tag line below via header note
d.rectangle([0, 752, W, 754], fill=BLACK)
text(16, 756, "Sources for tier-2: Ukraine General Staff \u00b7 KCNA \u00b7 Reuters \u00b7 Jerusalem District Court \u00b7 FCC \u00b7 WSJ \u00b7 markets", R(10), fill=DGREY)

# ---------- BRIEFS (y 772-936): 24 single-line, bold place-name ----------
briefs = [
    ("SPAIN", "snap election Sunday 29 Nov; S\u00e1nchez faces conservative challenge"),
    ("LONDON", "Tube strike Thu\u2013Fri, severe disruption; no Piccadilly/Circle all day"),
    ("PUERTO RICO", "Supreme Court cancels Luma Energy power contract 5\u20134"),
    ("SYRIA", "ISIL suicide attack kills 2 security personnel in Hasakah"),
    ("ZAMBIA", "bans protest against push to remove term limits"),
    ("DR CONGO", "summons Uganda envoy over Gen Muhoozi's threats"),
    ("UK\u2013EU", "treaty has 10-year termination clause; texts published Thu"),
    ("MURMANSK", "Gov. Chibis in pre-trial detention on corruption charges"),
    ("LEBANON", "to open second airport (Kleiat) next month"),
    ("ECUADOR", "minister: talks with US focused on reviewing operations"),
    ("GENEVA", "Gukesh\u2013Sindarov Game 3 under way, score 1\u20131"),
    ("LIVERPOOL", "beat Club Brugge 3\u20130; Lille beat Bayern 2\u20131"),
    ("BARCELONA", "beat Sabah 4\u20131; PSG draw 2\u20132 with Roma"),
    ("MIAMI", "FedEx MD-11 overruns runway Wed night; no injuries"),
    ("WASHINGTON", "Trump birthright-citizenship order blocked by 2nd judge"),
    ("DURAN DURAN", "guitarist Andy Taylor dies aged 65"),
    ("GAZA", "Israeli strikes kill Hamas security chief Abu al-Ouf"),
    ("IOWA", "US Army detonates 5 tons of lead azide; lead readings zero"),
    ("HONG KONG", "marks 1 year since Tai Po fire killed 168"),
    ("SEOUL", "Bank of Korea raises rate to 3.25%"),
    ("BRITAIN", "energy bills to rise 26% in January (Ofgem)"),
    ("TEHRAN", "US tells citizens to leave Iran as war fears grow"),
    ("ASIA", "stocks rebound as tariffs look milder; Kospi leads"),
    ("GAZA", "ceasefire fragile as strikes kill 11+ across Gaza"),
]
text(16, 770 - 14, "", B(12))  # spacer no-op
by = 770
for i, (place, clause) in enumerate(briefs):
    col = i % 2; row = i // 2
    x = 16 + col * 504; y = by + row * 13
    d.rectangle([x, y + 2, x + 4, y + 10], fill=RED)
    line = f"{place} \u2014 {clause}"
    # bold place-name: draw place bold, clause regular
    text(x + 10, y, place, B(12))
    pw_ = d.textlength(place + " ", font=B(12))
    text(x + 10 + pw_, y, fit("\u2014 " + clause, R(12), 504 - 10 - pw_ - 6), R(12))

# ---------- WORLD MAP + UTC TIMELINE (y 934-978) ----------
d.rectangle([0, 934, W, 978], fill=(200, 225, 240))
# simplified continents
d.ellipse([30, 940, 170, 972], fill=(120, 140, 110))   # N America
d.ellipse([190, 944, 280, 972], fill=(120, 140, 110))  # S America
d.ellipse([470, 940, 560, 972], fill=(120, 140, 110))  # Europe/Africa-ish
d.ellipse([580, 940, 720, 974], fill=(120, 140, 110))  # Asia
d.ellipse([760, 956, 830, 974], fill=(120, 140, 110))  # Oceania
for (px, py, n) in [(95, 952, "1"), (515, 950, "2"), (640, 956, "3"), (545, 962, "4")]:
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
    text(px, py - 7, n, B(11), fill=WHITE, anchor="ma")
text(850, 940, "1 NYC  2 BRUSSELS", B(11))
text(850, 956, "3 GULF  4 CAIRO", B(11))
d.rectangle([0, 978, W, 980], fill=BLACK)
text(512, 981, "UTC  00:00 SANAA BLAST  \u00b7  01:39 SAVASLEYKA  \u00b7  02:03 KIM NUKES  \u00b7  05:14 BOGOR 13 DEAD  \u00b7  05:44 EU SUMMIT  \u00b7  15:00 GUKESH GAME 3",
     B(11), anchor="ma")

# ---------- DATE CHECK (y 996-1024, two lines) ----------
d.rectangle([0, 996, W, 1024], fill=BLACK)
text(512, 997, "DATE CHECK \u2014 NOT TODAY: Shenzhou-24 launch + Tiangong boarding (25 Nov) \u00b7 Huawei verdict (25 Nov) \u00b7 Russia 500k war dead (25 Nov) \u00b7 Miss Universe (24 Nov)",
     B(10), fill=YEL, anchor="ma")
text(512, 1010, "COP31 (22 Nov) \u00b7 Nvidia reinstatement (23 Nov) \u00b7 Tai Po fire itself (26 Nov 2025 \u2014 today is the 1st anniversary) \u00b7 Cartagena hostages freed (25 Nov)",
     B(10), fill=YEL, anchor="ma")

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved entry.png", img.size)
