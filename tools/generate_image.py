#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page.

Run from the entry-v2 directory:
    python3 tools/generate_image.py
Writes entry.png (1024x1024, deterministic) next to main.py.
This script is only for local reproduction; the grader runs main.py,
which copies the PNG it produces here.
"""
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (90, 86, 78)
CREAM = (233, 226, 210)
WHITE = (255, 255, 255)
GOLD = (255, 214, 64)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_para(draw, x, y, text, font, max_width, fill=INK, gap=4):
    for line in wrap_text(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + gap
    return y


def pictogram(draw, cx, cy, kind, colour):
    """Flat white pictogram on a coloured disc, radius 34."""
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=colour)
    w = WHITE
    if kind == "flame":
        draw.polygon([(cx, cy - 22), (cx + 14, cy + 2), (cx + 6, cy + 16),
                      (cx - 6, cy + 16), (cx - 14, cy + 2)], fill=w)
        draw.ellipse([cx - 6, cy + 6, cx + 6, cy + 18], fill=colour)
    elif kind == "boxes":
        draw.rectangle([cx - 18, cy - 12, cx - 2, cy + 2], fill=w)
        draw.rectangle([cx + 2, cy - 12, cx + 18, cy + 2], fill=w)
        draw.rectangle([cx - 10, cy + 6, cx + 10, cy + 18], fill=w)
    elif kind == "store":
        draw.rectangle([cx - 18, cy - 4, cx + 18, cy + 18], fill=w)
        draw.polygon([(cx - 20, cy - 4), (cx + 20, cy - 4), (cx + 14, cy - 16),
                      (cx - 14, cy - 16)], fill=w)
    elif kind == "atom":
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=w)
        for start in (0, 60, 120):
            draw.arc([cx - 20, cy - 20, cx + 20, cy + 20],
                     start=start, end=start + 50, fill=w, width=4)
    elif kind == "nofly":
        draw.polygon([(cx - 18, cy + 4), (cx + 16, cy - 12), (cx + 10, cy + 2),
                      (cx + 18, cy + 12), (cx, cy + 6)], fill=w)
        draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=RED, width=5)
        draw.line([cx - 16, cy + 16, cx + 16, cy - 16], fill=RED, width=5)
    elif kind == "jet":
        draw.polygon([(cx - 20, cy + 8), (cx + 18, cy - 14), (cx + 12, cy + 2),
                      (cx + 20, cy + 14), (cx, cy + 8)], fill=w)
        draw.line([cx - 20, cy + 18, cx + 20, cy + 18], fill=w, width=3)
    elif kind == "sat":
        draw.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=w)
        draw.rectangle([cx - 26, cy - 4, cx - 10, cy + 4], outline=w, width=3)
        draw.rectangle([cx + 10, cy - 4, cx + 26, cy + 4], outline=w, width=3)
    elif kind == "factory":
        draw.rectangle([cx - 18, cy - 2, cx + 18, cy + 18], fill=w)
        draw.rectangle([cx - 14, cy - 16, cx - 6, cy - 2], fill=w)
        draw.rectangle([cx + 6, cy - 12, cx + 12, cy - 2], fill=w)


def build():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, SIZE - 9, SIZE - 9], outline=INK, width=4)

    # Masthead
    d.rectangle([8, 8, SIZE - 9, 112], fill=INK)
    d.text((28, 18), "THE WORLD IN ONE DAY",
           font=load(SERIF_BOLD, 54), fill=WHITE)
    d.text((28, 76), "THURSDAY  26  NOVEMBER  2026",
           font=load(SANS_BOLD, 22), fill=GOLD)
    d.text((830, 76), "EIGHT STORIES", font=load(SANS_BOLD, 18), fill=WHITE)

    y = 124
    # Lead: Cairo tanker fire
    d.rectangle([28, y, 996, y + 138], fill=WHITE, outline=INK, width=2)
    d.rectangle([28, y, 40, y + 138], fill=RED)
    d.text((58, y + 8), "MIDDLE EAST  \u2022  EGYPT  \u2014  LEAD STORY",
           font=load(SANS_BOLD, 19), fill=RED)
    d.text((58, y + 32), "CAIRO TANKER FIRE KILLS 31",
           font=load(SERIF_BOLD, 40), fill=INK)
    draw_para(d, 58, y + 86,
              "A fuel tanker overturned and caught fire on a busy Cairo ring road. "
              "At least 31 people were killed and 21 injured, Egypt's health ministry said.",
              load(SANS_REG, 20), 800)
    pictogram(d, 928, y + 69, "flame", RED)

    # Second: Trump tariffs
    y += 150
    d.rectangle([28, y, 996, y + 122], fill=CREAM, outline=INK, width=2)
    d.text((58, y + 8), "TRADE  \u2022  UNITED STATES",
           font=load(SANS_BOLD, 19), fill=NAVY)
    d.text((58, y + 32), "TRUMP TARIFFS HIT 14 PARTNERS",
           font=load(SERIF_BOLD, 30), fill=INK)
    draw_para(d, 58, y + 74,
              "Washington unveiled proposed tariffs on 14 economies, "
              "including China, the EU, Japan, South Korea, India and Vietnam.",
              load(SANS_REG, 19), 800)
    pictogram(d, 928, y + 61, "boxes", NAVY)

    # Grid: six stories, 2 columns x 3 rows
    y += 134
    grid = [
        ("LATIN AMERICA  \u2022  COLOMBIA", "76 HOSTAGES FREED IN CARTAGENA",
         "Security forces stormed a supermarket after a 17-hour siege and rescued all 76 hostages.",
         "store", (176, 92, 0)),
        ("ASIA  \u2022  NORTH KOREA", "PYONGYANG EXPELS SWISS DIPLOMAT",
         "North Korea ordered Switzerland's top diplomat to leave in 48 hours, as Kim called for wider tactical nuclear deployment.",
         "atom", (120, 20, 20)),
        ("EUROPE  \u2022  POLAND", "NO-FLY ZONE AT UKRAINE BORDER",
         "Poland will create a no-fly zone near the Ukrainian border after airspace incursions blamed on Russia.",
         "nofly", NAVY),
        ("WAR IN UKRAINE", "STRIKE DAMAGES 5 JETS AT AIRBASE",
         "Ukraine said it struck the Savasleyka airbase east of Moscow, damaging three MiG-31 jets and two Su-34 bombers.",
         "jet", (90, 90, 90)),
        ("SPACE  \u2022  TECHNOLOGY", "FCC CLEARS SPACEX: 1M SATELLITES",
         "The US regulator approved SpaceX to deploy up to one million satellites for orbital data centres.",
         "sat", (0, 90, 120)),
        ("ASIA  \u2022  BANGLADESH", "GARMENT WORKERS WIN 36% PAY RISE",
         "Bangladesh raised the minimum wage for garment workers after weeks of protests.",
         "factory", (0, 120, 60)),
    ]
    cw, ch, gap = 474, 164, 12
    for i, (tag, head, body, kind, col) in enumerate(grid):
        x = 28 + (i % 2) * (cw + gap)
        yy = y + (i // 2) * (ch + gap)
        d.rectangle([x, yy, x + cw, yy + ch], fill=WHITE, outline=INK, width=2)
        d.text((x + 16, yy + 8), tag, font=load(SANS_BOLD, 16), fill=col)
        hy = draw_para(d, x + 16, yy + 30, head, load(SERIF_BOLD, 23), cw - 104)
        draw_para(d, x + 16, max(hy + 4, yy + 94), body, load(SANS_REG, 17), cw - 32)
        pictogram(d, x + cw - 48, yy + 46, kind, col)

    # Ticker + footer
    y += 3 * ch + 2 * gap + 12
    d.rectangle([28, y, 996, y + 44], fill=INK)
    d.text((40, y + 11),
           "ALSO TODAY:  Macy's parade postponed  \u2022  Malaysia sues Google $146m  \u2022  Saudi intercepts Houthi missiles",
           font=load(SANS_BOLD, 15), fill=WHITE)
    d.text((28, y + 54),
           "Reported Thursday 26 November 2026  \u2022  Sources in the repository README",
           font=load(SANS_REG, 15), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    build()
