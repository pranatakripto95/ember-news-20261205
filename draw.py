#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Saturday 5 December 2026.

Every story on the page was reported on 5 December 2026 (Reuters, AP, BBC,
BLS, One Turn / Horizon round-ups of that day). The picture is drawn entirely
with PIL shapes and text -- no photo, no download, no copied image.

Run:  python3 draw.py        -> writes entry.png (1024x1024, under 1 MiB)
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (20, 20, 20)
FAINT = (90, 84, 72)
RED = (163, 22, 33)
NAVY = (18, 38, 63)
GOLD = (176, 124, 24)
SEA = (16, 52, 84)
FLAME = (232, 116, 28)
EMBER = (214, 48, 32)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrapped(draw, text, fnt, width, x, y, fill=INK, gap=4):
    """Draw text wrapped to a pixel width; returns the y below the last line."""
    line = ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
            y += fnt.size + gap
            line = word
    if line:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, fill=RED):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=fill)
    return y + 22


def story(draw, x, y, w, kick, head, body, head_size=25):
    y = kicker(draw, x, y, kick)
    y = wrapped(draw, head, font(SERIF, head_size), w, x, y, gap=2)
    y += 4
    y = wrapped(draw, body, font(SERIF_R, 16), w, x, y, gap=3)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

    # ---- masthead ------------------------------------------------------
    title = "THE WORLD TODAY"
    tf = font(SERIF, 66)
    d.text(((W - d.textlength(title, font=tf)) / 2, 26), title,
           font=tf, fill=INK)
    rule(d, 36, W - 36, 112, width=5)
    rule(d, 36, W - 36, 120, width=1)
    rule(d, 36, W - 36, 124, fill=GOLD, width=2)
    dateline = "SATURDAY, 5 DECEMBER 2026  •  ONE DAY, ONE PAGE, THE WHOLE WORLD"
    df = font(SANS_B, 17)
    d.text(((W - d.textlength(dateline, font=df)) / 2, 130), dateline,
           font=df, fill=RED)

    # ---- hero: Hormuz --------------------------------------------------
    hy = 168
    rule(d, 36, W - 36, hy, width=2)
    kicker(d, 36, hy + 10, "TOP STORY  —  STRAIT OF HORMUZ")
    hf = font(SERIF, 44)
    y = hy + 36
    y = wrapped(d, "F-16 DOWN AS TANKERS", hf, 560, 36, y, gap=0)
    y = wrapped(d, "BURN OFF HORMUZ", hf, 560, 36, y, gap=0)
    deck = ("A U.S. fighter jet crashes near the strait and its pilot is "
            "rescued by a drone boat off Oman, as two tankers catch fire off "
            "the UAE coast after attacks. Iran says the jet was hit by "
            "friendly fire.")
    y = wrapped(d, deck, font(SERIF_R, 18), 560, 36, y + 8, gap=4)

    # hero picture: burning sea, drawn, not photographed
    gx, gy, gw, gh = 636, hy + 12, 352, 268
    d.rectangle([gx, gy, gx + gw, gy + gh], fill=NAVY)
    d.rectangle([gx, gy, gx + gw, gy + 92], fill=(232, 196, 138))
    sun_x, sun_y = gx + 268, gy + 52
    d.ellipse([sun_x - 26, sun_y - 26, sun_x + 26, sun_y + 26],
              fill=(240, 178, 84))
    d.polygon([(gx + 40, gy + 92), (gx + 120, gy + 92), (gx + 80, gy + 58)],
              fill=(120, 96, 84))
    d.polygon([(gx + 150, gy + 92), (gx + 260, gy + 92), (gx + 205, gy + 44)],
              fill=(96, 80, 72))
    # sea
    d.rectangle([gx, gy + 92, gx + gw, gy + gh], fill=SEA)
    for i, yy in enumerate(range(gy + 118, gy + gh - 8, 26)):
        d.line([(gx + 8 + (i % 2) * 14, yy), (gx + gw - 8, yy)],
               fill=(52, 104, 148), width=3)
    # tanker, listing, on fire
    tx, ty = gx + 46, gy + 168
    d.polygon([(tx, ty), (tx + 190, ty), (tx + 172, ty + 34),
               (tx + 12, ty + 34)], fill=(24, 24, 28))
    d.rectangle([tx + 60, ty - 30, tx + 104, ty], fill=(24, 24, 28))
    d.rectangle([tx + 116, ty - 18, tx + 146, ty], fill=(24, 24, 28))
    d.line([(tx + 82, ty - 30), (tx + 82, ty - 52)], fill=(24, 24, 28),
           width=4)
    for fx, fh, col in [(tx + 66, 70, FLAME), (tx + 92, 90, EMBER),
                        (tx + 122, 62, FLAME)]:
        d.polygon([(fx - 14, ty - 30), (fx + 14, ty - 30),
                   (fx, ty - 30 - fh)], fill=col)
    d.ellipse([tx + 60, ty - 118, tx + 150, ty - 58], fill=(110, 104, 96))
    d.ellipse([tx + 96, ty - 132, tx + 168, ty - 82], fill=(140, 134, 126))
    # jet overhead, banking away over the strait
    jx, jy = gx + 246, gy + 122
    d.polygon([(jx - 52, jy), (jx + 46, jy - 9), (jx + 66, jy),
               (jx + 46, jy + 9), (jx - 52, jy + 6)], fill=(230, 228, 220))
    d.polygon([(jx - 10, jy - 6), (jx + 6, jy - 30), (jx + 18, jy - 6)],
              fill=(230, 228, 220))
    d.polygon([(jx - 10, jy + 6), (jx + 2, jy + 26), (jx + 14, jy + 6)],
              fill=(210, 208, 200))
    d.text((gx + 8, gy + gh - 26), "THE STRAIT, AT DAWN — DRAWN SCENE",
           font=font(SANS_B, 11), fill=(210, 205, 190))
    rule(d, 36, W - 36, 452, width=2)

    # ---- middle row: three stories -------------------------------------
    my = 470
    col_w, gap_x = 300, 28
    xs = [36, 36 + col_w + gap_x, 36 + 2 * (col_w + gap_x)]
    story(d, xs[0], my, col_w, "PAKISTAN",
          "Gunmen storm copper mine, take hostages",
          "Militants attack the Reko Diq copper-gold mine in Balochistan, "
          "killing five people and seizing about two dozen hostages.",
          head_size=24)
    story(d, xs[1], my, col_w, "UKRAINE",
          "Russian strikes kill four in Kyiv",
          "Missiles hit Kyiv and nearby Kaniv overnight; President Zelenskyy "
          "attributes four deaths to the attacks, with more wounded.",
          head_size=24)
    story(d, xs[2], my, col_w, "CHINA",
          "Tunnel truck fire kills 26 in Fujian",
          "A truck catches fire in an expressway tunnel in Fujian province; "
          "state media put the death toll at 26.",
          head_size=24)
    for x in (xs[1] - 14, xs[2] - 14):
        d.line([(x, my), (x, 700)], fill=(190, 182, 164), width=1)
    rule(d, 36, W - 36, 712, width=2)

    # ---- lower row: three stories --------------------------------------
    ly = 730
    story(d, xs[0], ly, col_w, "RUSSIA",
          "Blast kills five at nuclear centre",
          "An explosion at the Sarov nuclear research centre kills five "
          "people; officials say radiation levels are normal.",
          head_size=24)
    story(d, xs[1], ly, col_w, "ECONOMY",
          "U.S. sheds jobs; stocks slide",
          "Employers cut 6,000 jobs in November, against 90,000 expected. "
          "The S&P 500 falls 1.5% as AI worries hit Nvidia and tech.",
          head_size=24)
    story(d, xs[2], ly, col_w, "GAMBIA",
          "Gambians vote on a third term",
          "Voters go to the polls as President Barrow seeks a third term in "
          "an election watched across West Africa.",
          head_size=24)
    for x in (xs[1] - 14, xs[2] - 14):
        d.line([(x, ly), (x, 912)], fill=(190, 182, 164), width=1)
    rule(d, 36, W - 36, 924, width=2)

    # ---- in brief + markets --------------------------------------------
    brief = ("IN BRIEF — Tianwen-2 samples asteroid Kamo‘oalewa  •  $40 HIV "
             "drug reaches Zambia  •  UN: strongest El Niño on record  •  "
             "Fort Hood gunman faces first U.S. military execution since "
             "1945  •  Mike Waltz named White House press secretary")
    y = wrapped(d, brief, font(SANS, 14), W - 72, 36, 936, fill=FAINT, gap=3)
    rule(d, 36, W - 36, 986, width=1)
    markets = "S&P 500  7,297  −1.47%      NASDAQ  −2.37%      DOW  50,761  −0.77%      BRENT  $91.63      GOLD  $3,783"
    mf = font(SANS_B, 14)
    d.text(((W - d.textlength(markets, font=mf)) / 2, 994), markets,
           font=mf, fill=INK)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
