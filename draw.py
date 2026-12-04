#!/usr/bin/env python3
"""Render the make.fun news-image-20261203 entry with Pillow.

A newspaper front page, 1024x1024, summing up Thursday 3 December 2026:
a masthead naming the day, one lead story, four main stories, a climate
band and a ticker of twelve more stories, all as reported on 3 Dec 2026.
Run locally only: python3 draw.py  ->  entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (250, 246, 236)
INK = (20, 20, 20)
RED = (176, 42, 30)
BLUE = (31, 58, 95)
GOLD = (201, 162, 39)
GREY = (90, 86, 78)
PANEL = (255, 253, 247)
RULE = (20, 20, 20)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap on pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text; returns the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tanker(draw, x, y, s):
    """Oil tanker with a mine-blast burst above it. s = box size."""
    # sea
    draw.rectangle([x, y + int(s * 0.78), x + s, y + s], fill=(58, 110, 145))
    draw.line([x, y + int(s * 0.82), x + s, y + int(s * 0.82)],
              fill=(255, 255, 255), width=2)
    # hull
    hull = [(x + int(s * 0.06), y + int(s * 0.62)),
            (x + int(s * 0.94), y + int(s * 0.62)),
            (x + int(s * 0.84), y + int(s * 0.80)),
            (x + int(s * 0.16), y + int(s * 0.80))]
    draw.polygon(hull, fill=(150, 40, 32))
    # deck containers
    draw.rectangle([x + int(s * 0.16), y + int(s * 0.44),
                    x + int(s * 0.40), y + int(s * 0.62)], fill=(31, 58, 95))
    draw.rectangle([x + int(s * 0.44), y + int(s * 0.44),
                    x + int(s * 0.68), y + int(s * 0.62)], fill=(201, 162, 39))
    draw.rectangle([x + int(s * 0.72), y + int(s * 0.38),
                    x + int(s * 0.88), y + int(s * 0.62)], fill=(240, 240, 235))
    # blast burst
    cx, cy, r = x + int(s * 0.50), y + int(s * 0.22), int(s * 0.16)
    pts = []
    import math
    for i in range(16):
        ang = math.pi * 2 * i / 16
        rr = r if i % 2 == 0 else int(r * 0.45)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(255, 176, 32))
    draw.ellipse([cx - int(r * 0.4), cy - int(r * 0.4),
                  cx + int(r * 0.4), cy + int(r * 0.4)], fill=(176, 42, 30))


def blast_building(draw, x, y, s):
    """City building with an explosion burst above it."""
    import math
    # building
    draw.rectangle([x + int(s * 0.18), y + int(s * 0.42),
                    x + int(s * 0.82), y + int(s * 0.92)], fill=(31, 58, 95))
    for row in range(3):
        for col in range(4):
            wx = x + int(s * (0.26 + col * 0.14))
            wy = y + int(s * (0.50 + row * 0.13))
            draw.rectangle([wx, wy, wx + int(s * 0.07), wy + int(s * 0.06)],
                           fill=(250, 246, 236))
    # roof line
    draw.rectangle([x + int(s * 0.14), y + int(s * 0.40),
                    x + int(s * 0.86), y + int(s * 0.44)], fill=(20, 20, 20))
    # burst
    cx, cy, r = x + int(s * 0.50), y + int(s * 0.22), int(s * 0.15)
    pts = []
    for i in range(16):
        ang = math.pi * 2 * i / 16
        rr = r if i % 2 == 0 else int(r * 0.45)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(255, 176, 32))
    draw.ellipse([cx - int(r * 0.38), cy - int(r * 0.38),
                  cx + int(r * 0.38), cy + int(r * 0.38)], fill=(176, 42, 30))


def dome(draw, x, y, s):
    """Parliament dome with a ballot box."""
    # dome
    draw.pieslice([x + int(s * 0.22), y + int(s * 0.18),
                   x + int(s * 0.78), y + int(s * 0.74)],
                  start=180, end=360, fill=(31, 58, 95))
    draw.rectangle([x + int(s * 0.22), y + int(s * 0.46),
                    x + int(s * 0.78), y + int(s * 0.88)], fill=(31, 58, 95))
    draw.rectangle([x + int(s * 0.16), y + int(s * 0.86),
                    x + int(s * 0.84), y + int(s * 0.92)], fill=(20, 20, 20))
    # flag
    draw.line([x + int(s * 0.50), y + int(s * 0.04),
               x + int(s * 0.50), y + int(s * 0.20)], fill=(20, 20, 20), width=3)
    draw.polygon([(x + int(s * 0.50), y + int(s * 0.04)),
                  (x + int(s * 0.72), y + int(s * 0.09)),
                  (x + int(s * 0.50), y + int(s * 0.14))], fill=(176, 42, 30))
    # door
    draw.rectangle([x + int(s * 0.44), y + int(s * 0.64),
                    x + int(s * 0.56), y + int(s * 0.86)], fill=(250, 246, 236))


def bitcoin(draw, x, y, s):
    """Gold coin with a bold B."""
    cx, cy, r = x + s // 2, y + s // 2, int(s * 0.42)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(201, 162, 39))
    draw.ellipse([cx - int(r * 0.82), cy - int(r * 0.82),
                  cx + int(r * 0.82), cy + int(r * 0.82)],
                 outline=(255, 255, 255), width=3)
    fnt = font(FONTB, int(s * 0.52))
    draw.text((cx, cy), "B", font=fnt, fill=(255, 255, 255), anchor="mm")


def parliament(draw, x, y, s):
    """Columned parliament building."""
    # pediment
    draw.polygon([(x + int(s * 0.10), y + int(s * 0.42)),
                  (x + int(s * 0.90), y + int(s * 0.42)),
                  (x + int(s * 0.50), y + int(s * 0.18))], fill=(176, 42, 30))
    # columns
    for i in range(4):
        cx0 = x + int(s * (0.16 + i * 0.19))
        draw.rectangle([cx0, y + int(s * 0.46), cx0 + int(s * 0.09),
                        y + int(s * 0.88)], fill=(31, 58, 95))
    # base + steps
    draw.rectangle([x + int(s * 0.08), y + int(s * 0.88),
                    x + int(s * 0.92), y + int(s * 0.94)], fill=(20, 20, 20))


def sun_waves(draw, x, y, s):
    """Sun over three waves (El Nino heat + ocean)."""
    import math
    cx, cy, r = x + int(s * 0.50), y + int(s * 0.30), int(s * 0.20)
    for i in range(8):
        ang = math.pi * 2 * i / 8
        x1 = cx + int(r * 1.25 * math.cos(ang))
        y1 = cy + int(r * 1.25 * math.sin(ang))
        x2 = cx + int(r * 1.65 * math.cos(ang))
        y2 = cy + int(r * 1.65 * math.sin(ang))
        draw.line([x1, y1, x2, y2], fill=(255, 176, 32), width=4)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 176, 32))
    for i, wy in enumerate((0.62, 0.74, 0.86)):
        draw.arc([x + int(s * 0.08), y + int(s * wy * 100 // 100) - int(s * 0.06),
                  x + int(s * 0.92), y + int(s * wy * 100 // 100) + int(s * 0.06)],
                 start=180, end=360, fill=(58, 110, 145), width=4)


def story_cell(draw, box, kicker, headline, body, icon=None):
    """One panel: kicker, headline, body, optional icon top-right."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=RULE, width=2)
    pad = 14
    tx = x0 + pad
    ty = y0 + 10
    icon_w = 0
    if icon is not None:
        icon(draw, x1 - 84, y0 + 8, 76)
        icon_w = 92
    draw.text((tx, ty), kicker, font=font(FONTB, 15), fill=RED)
    ty += 24
    ty = para(draw, (tx, ty), headline, font(FONTB, 24),
              x1 - tx - pad - icon_w, 29)
    ty += 4
    para(draw, (tx, ty), body, font(FONT, 17),
         x1 - tx - pad, 22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # frame
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=4)

    # ---- masthead ----
    d.text((W // 2, 30), "THE WORLD IN ONE DAY",
           font=font(FONTB, 52), fill=INK, anchor="mt")
    d.text((W // 2, 92), "THURSDAY  ·  3 DECEMBER 2026",
           font=font(FONTB, 38), fill=RED, anchor="mt")
    d.line([28, 138, W - 28, 138], fill=INK, width=3)
    d.text((W // 2, 146), "Six stories that defined the day — and the rest of the world's news",
           font=font(FONT, 18), fill=GREY, anchor="mt")

    # ---- lead story: Hormuz ----
    lx0, ly0, lx1, ly1 = 28, 178, W - 28, 348
    d.rectangle([lx0, ly0, lx1, ly1], fill=PANEL, outline=RULE, width=2)
    tanker(d, lx0 + 16, ly0 + 18, 140)
    tx = lx0 + 176
    d.text((tx, ly0 + 12), "STRAIT OF HORMUZ  —  MIDDLE EAST",
           font=font(FONTB, 16), fill=RED)
    ty = para(d, (tx, ly0 + 38), "TANKER HITS MINE IN STRAIT OF HORMUZ",
              font(FONTB, 31), lx1 - tx - 16, 37)
    para(d, (tx, ty + 6),
         "Iran says a tanker exploded and burned after striking a sea mine "
         "while leaving the strait; US drones were also hit as Trump weighs "
         "a response.", font(FONT, 20), lx1 - tx - 16, 26)

    # ---- 2x2 grid ----
    gy0, gh, gap = 360, 168, 12
    cw = (W - 56 - gap) // 2
    cells = [
        ("KYIV  —  EUROPE",
         "RUSSIAN STRIKES HIT KYIV SHOPPING CENTRE",
         "At least four killed in the Obolon district; blasts damage the "
         "German embassy and Berlin summons Moscow's envoy.",
         blast_building),
        ("ISRAEL  —  POLITICS",
         "EISENKOT BACK ON TRACK TO OUST NETANYAHU",
         "Allied lawmakers break ranks to back a coalition bid against "
         "the prime minister.",
         dome),
        ("MARKETS  —  TECHNOLOGY",
         "BITCOIN CRASHES AS AI THREATENS ENCRYPTION",
         "Bitcoin falls to a two-year low after US warnings that AI could "
         "break today's cryptography; the NSA urges a post-quantum switch.",
         bitcoin),
        ("INDIA  —  ASIA",
         "INDIA VOTES TO EXPAND ITS PARLIAMENT",
         "Parliament passes delimitation bills adding seats in one of the "
         "biggest electoral reforms in decades.",
         parliament),
    ]
    for i, (kicker, head, body, icon) in enumerate(cells):
        cx0 = 28 + (i % 2) * (cw + gap)
        cy0 = gy0 + (i // 2) * (gh + gap)
        story_cell(d, (cx0, cy0, cx0 + cw, cy0 + gh),
                   kicker, head, body, icon)

    # ---- climate band: El Nino ----
    by0, by1 = 720, 806
    d.rectangle([28, by0, W - 28, by1], fill=(232, 244, 248),
                outline=RULE, width=2)
    sun_waves(d, 44, by0 + 8, 70)
    tx = 130
    d.text((tx, by0 + 10), "CLIMATE  —  SCIENCE",
           font=font(FONTB, 15), fill=RED)
    d.text((tx, by0 + 32), "STRONGEST EL NIÑO ON RECORD, SAYS WMO",
           font=font(FONTB, 24), fill=INK)
    para(d, (tx, by0 + 62),
         "The UN weather agency confirms this year's El Niño is the "
         "strongest since the 1950s.",
         font(FONT, 17), W - 28 - tx - 16, 22)

    # ---- ticker ----
    ty0 = 822
    d.text((28, ty0), "ALSO ON 3 DECEMBER 2026",
           font=font(FONTB, 20), fill=INK)
    d.line([28, ty0 + 30, W - 28, ty0 + 30], fill=INK, width=2)
    ticker = [
        "Huang testifies to Senate over China spy links",
        "US Supreme Court split over AR-15 bans",
        "Houthi strike kills Syria navy chief in Saudi drill",
        "Gaza storms flood 20,000 tents; US troops in 60 days",
        "Denmark, France sign nuclear-deterrence pact",
        "EU orders Meta to curb AI scam ads",
        "China unveils light stealth fighter",
        "Europa Clipper slingshots past Earth to Jupiter",
        "US Senate votes to release more Epstein files",
        "Spotify Wrapped: Bad Bunny tops chart, 5th time",
        "Xi Jinping meets Kim Jong Un",
        "Papua New Guinea rejects Bougainville bid",
    ]
    col_w = (W - 56) // 2
    tick_fnt = font(FONT, 15)
    for i, item in enumerate(ticker):
        col = i % 2
        row = i // 2
        x = 28 + col * col_w
        y = ty0 + 38 + row * 22
        text = "•  " + item
        # Never let a ticker line cross into the other column: shrink
        # the font until it fits the column.
        size = 15
        while d.textlength(text, font=tick_fnt) > col_w - 12 and size > 11:
            size -= 1
            tick_fnt = font(FONT, size)
        d.text((x, y), text, font=tick_fnt, fill=INK)
        tick_fnt = font(FONT, 15)

    # ---- footer ----
    d.text((W // 2, 996), "Sources: Reuters · AP · BBC · WMO · NSA — as reported on 3 Dec 2026",
           font=font(FONT, 13), fill=GREY, anchor="mt")

    out = os.path.join(HERE, "entry.png")
    # Palette PNG: the page is flat colours plus antialiased text, so 96
    # colours keep it visually identical at well under half the RGB size.
    # (Kept small on purpose: the GitHub push path caps one argument.)
    pal = img.convert("RGB").quantize(
        colors=96, method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE)
    pal.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
