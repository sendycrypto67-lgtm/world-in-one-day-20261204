# render.py — draws the news front page for Friday 4 December 2026.
# Build-time only: the entry program (main.ts) just copies the PNG it makes.
# Deterministic: same inputs, same bytes (PIL writes no timestamps into PNG).
# Run: python3 render.py  ->  entry.png (1024x1024, under 1 MiB)

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (20, 20, 20)
RED = (178, 34, 24)
NAVY = (20, 42, 84)
GOLD = (201, 162, 39)
GRAY = (90, 86, 78)
DARK = (20, 33, 61)
WHITE = (255, 255, 255)
GREEN = (0, 102, 62)
GREEN_D = (0, 74, 44)
BLUE = (24, 90, 160)
ORANGE = (232, 126, 32)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Outer frame
d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=3)

# ---------- Masthead ----------
center(d, 26, "THE WORLD IN ONE DAY", font(SERIF_B, 66), INK)
d.line([28, 116, W - 28, 116], fill=INK, width=3)
center(d, 126, "FRIDAY, 4 DECEMBER 2026", font(SANS_B, 26), INK)
d.line([28, 164, W - 28, 164], fill=INK, width=2)
d.line([28, 169, W - 28, 169], fill=INK, width=1)

# ---------- Lead story: Nvidia / Jensen Huang ----------
LX0, LY0, LX1, LY1 = 28, 184, W - 28, 478
d.rectangle([LX0, LY0, LX1, LY1], fill=WHITE, outline=INK, width=2)
d.text((48, 200), "THE LEAD STORY", font=font(SANS_B, 15), fill=RED)
d.text((48, 224), "THE CHIP KING", font=font(SERIF_B, 58), fill=INK)
d.text((48, 284), "ON TRIAL", font=font(SERIF_B, 58), fill=INK)
d.text((48, 352), "Senators grill Jensen Huang for 3 hours", font=font(SANS_B, 24), fill=INK)
body = ("The DOJ subpoenas Nvidia as senators call its chief a liar over AI chips "
        "reaching China. Records back to 2023 demanded; the board may be next.")
for i, line in enumerate(wrap(d, body, font(SANS, 19), 556)):
    d.text((48, 392 + i * 26), line, font=font(SANS, 19), fill=(60, 58, 52))

# Chip illustration: green processor with gold pins, circuit traces
chip_x0, chip_y0, chip_x1, chip_y1 = 668, 216, 908, 416
# circuit traces from chip to the panel edges
for ty in (250, 300, 350, 400):
    d.line([chip_x1, ty, 956, ty], fill=GOLD, width=3)
    d.ellipse([950, ty - 5, 960, ty + 5], fill=GOLD)
# pins
for px in range(chip_x0 + 20, chip_x1 - 10, 30):
    d.rectangle([px, chip_y0 - 14, px + 14, chip_y0], fill=GOLD, outline=INK, width=1)
    d.rectangle([px, chip_y1, px + 14, chip_y1 + 14], fill=GOLD, outline=INK, width=1)
for py in range(chip_y0 + 20, chip_y1 - 10, 30):
    d.rectangle([chip_x0 - 14, py, chip_x0, py + 14], fill=GOLD, outline=INK, width=1)
    d.rectangle([chip_x1, py, chip_x1 + 14, py + 14], fill=GOLD, outline=INK, width=1)
d.rectangle([chip_x0, chip_y0, chip_x1, chip_y1], fill=GREEN_D, outline=INK, width=2)
d.rectangle([chip_x0 + 34, chip_y0 + 34, chip_x1 - 34, chip_y1 - 34],
            fill=GREEN, outline=GOLD, width=2)
center(d, 292, "NVDA", font(SANS_B, 44), WHITE, chip_x0, chip_x1)
# red "SUBPOENAED" stamp tag under the chip
d.rectangle([668, 440, 956, 468], fill=RED)
center(d, 444, "DOJ SUBPOENA", font(SANS_B, 15), WHITE, 668, 956)

# ---------- Row 2: Riemann / Kyiv ----------
def panel(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=INK, width=2)


PY0, PY1 = 494, 748
# Panel A: Riemann hypothesis
panel(28, PY0, 500, PY1)
d.text((48, 510), "SCIENCE", font=font(SANS_B, 14), fill=RED)
d.text((48, 532), "A PROOF NO ONE", font=font(SERIF_B, 30), fill=INK)
d.text((48, 566), "CAN READ", font=font(SERIF_B, 30), fill=INK)
riem = ("An AI and a mathematician claim the Riemann hypothesis, a 167-year-old "
        "puzzle. The $1 million prize? Still undecided.")
for i, line in enumerate(wrap(d, riem, font(SANS, 18), 432)):
    d.text((48, 606 + i * 24), line, font=font(SANS, 18), fill=(60, 58, 52))
# Zeta glyph + gold check + caption
d.text((48, 678), "\u03b6(s) = 0", font=font(SERIF_B, 44), fill=NAVY)
d.line([268, 706, 284, 722], fill=GOLD, width=6)
d.line([284, 722, 318, 684], fill=GOLD, width=6)
d.text((48, 728), "17.4 MILLION LINES OF LEAN CODE", font=font(SANS_B, 13), fill=GRAY)

# Panel B: Kyiv mall strike
panel(524, PY0, 996, PY1)
d.text((544, 510), "EUROPE", font=font(SANS_B, 14), fill=RED)
d.text((544, 532), "MALL HIT AS KYIV", font=font(SERIF_B, 30), fill=INK)
d.text((544, 566), "IS STRUCK AGAIN", font=font(SERIF_B, 30), fill=INK)
kyiv = ("Four killed at the Oasis mall in Obolon, the third straight day of "
        "strikes. 24 died across Ukraine the day before.")
for i, line in enumerate(wrap(d, kyiv, font(SANS, 18), 432)):
    d.text((544, 612 + i * 24), line, font=font(SANS, 18), fill=(60, 58, 52))
# Blast starburst
bx, by = 938, 700
burst = []
for k in range(16):
    r = 26 if k % 2 == 0 else 11
    a = -math.pi / 2 + k * math.pi / 8
    burst.append((bx + r * math.cos(a), by + r * math.sin(a)))
d.polygon(burst, fill=ORANGE, outline=INK, width=1)
d.text((544, 724), "OASIS CENTRE, OBOLON", font=font(SANS_B, 14), fill=GRAY)

# ---------- Row 3: El Nino / India ----------
QY0, QY1 = 764, 936
panel(28, QY0, 500, QY1)
d.text((48, 780), "CLIMATE", font=font(SANS_B, 14), fill=RED)
d.text((48, 802), "STRONGEST EL NI\u00d1O", font=font(SERIF_B, 28), fill=INK)
d.text((48, 834), "EVER RECORDED", font=font(SERIF_B, 28), fill=INK)
nino = "UN: the strongest El Ni\u00f1o on record is set to peak in December and January."
for i, line in enumerate(wrap(d, nino, font(SANS, 17), 432)):
    d.text((48, 878 + i * 23), line, font=font(SANS, 17), fill=(60, 58, 52))
# Sun over waves (kept right of the headlines, below the body text)
sx, sy = 458, 826
d.ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=GOLD, outline=INK, width=1)
for k in range(8):
    a = k * math.pi / 4
    d.line([sx + 24 * math.cos(a), sy + 24 * math.sin(a),
            sx + 33 * math.cos(a), sy + 33 * math.sin(a)], fill=GOLD, width=3)
d.arc([340, 900, 470, 930], 180, 360, fill=BLUE, width=3)
d.arc([390, 910, 496, 934], 180, 360, fill=BLUE, width=3)

panel(524, QY0, 996, QY1)
d.text((544, 780), "ASIA", font=font(SANS_B, 14), fill=RED)
d.text((544, 802), "ONE IN THREE SEATS", font=font(SERIF_B, 28), fill=INK)
d.text((544, 834), "FOR WOMEN", font=font(SERIF_B, 28), fill=INK)
india = ("Parliament passes the women's reservation and delimitation bills "
         "in New Delhi.")
for i, line in enumerate(wrap(d, india, font(SANS, 17), 432)):
    d.text((544, 878 + i * 23), line, font=font(SANS, 17), fill=(60, 58, 52))
# Big "33%" badge, clear of the two body lines
d.text((884, 894), "33%", font=font(SERIF_B, 40), fill=NAVY)

# ---------- Footer ticker ----------
d.rectangle([28, 946, 996, 1002], fill=DARK)
ticker = ("ALSO TODAY:  Turkey quake 5.5 hits \u00c7orum  \u2022  "
          "Gaza storm kills a child, 5,000 shelters hit  \u2022  "
          "Gukesh draws game 7 at World Chess  \u2022  "
          "Kim heads home from China  \u2022  "
          "Robot solves a Rubik's Cube in 0.081s")
tlines = wrap(d, ticker, font(SANS_B, 16), 936)
for i, line in enumerate(tlines[:2]):
    d.text((48, 954 + i * 21), line, font=font(SANS_B, 16), fill=WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
