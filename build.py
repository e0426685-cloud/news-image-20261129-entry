#!/usr/bin/env python3
"""Build the news-image-20261129 broadsheet entry.png.

Fresh, from-scratch render of 'The World Today - Sunday 29 November 2026'
using Pillow. Only this build script uses PIL; the graded entrypoint
(main.py) is standard-library only and just copies entry.png to /output.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 243, 230)
INK = (26, 26, 26)
RED = (164, 30, 34)
GREY = (96, 90, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, maxw, fill, leading=5):
    for line in wrap(draw, text, fnt, maxw):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, size=21):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 8


def headline(draw, x, y, text, size, maxw, leading=4):
    fnt = font(SERIF_B, size)
    for line in wrap(draw, text, fnt, maxw):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += size + leading
    return y


def draw_ballot_box(draw, x, y, w, h):
    # Spanish flag bands above a ballot box.
    fw, fh = w, int(h * 0.42)
    draw.rectangle([x, y, x + fw, y + fh], fill=(170, 21, 27))
    draw.rectangle([x, y + fh // 4, x + fw, y + 3 * fh // 4], fill=(241, 191, 0))
    draw.line([(x + 8, y + fh), (x + 8, y + h)], fill=INK, width=4)
    bx, by, bw, bh = x + 30, y + fh + 18, w - 60, h - fh - 26
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(52, 52, 52))
    draw.rectangle([bx + bw // 4, by + 8, bx + 3 * bw // 4, by + 14], fill=PAPER)
    draw.rectangle([bx + bw // 3, by - 26, bx + 2 * bw // 3, by + 10],
                   fill=(255, 255, 255), outline=INK, width=2)
    draw.line([(bx + bw // 3 + 8, by - 16), (bx + 2 * bw // 3 - 8, by - 16)],
              fill=INK, width=2)
    draw.line([(bx + bw // 3 + 8, by - 8), (bx + 2 * bw // 3 - 8, by - 8)],
              fill=INK, width=2)


def draw_mine(draw, cx, cy, r):
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        draw.line([(cx + int(r * 0.8 * math.cos(a)), cy + int(r * 0.8 * math.sin(a))),
                   (cx + int((r + 11) * math.cos(a)), cy + int((r + 11) * math.sin(a)))],
                  fill=INK, width=3)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)


def draw_scales(draw, x, y, w, h):
    cx = x + w // 2
    top = y + 4
    draw.line([(cx, top), (cx, y + h - 6)], fill=INK, width=3)
    draw.line([(cx - 42, top + 12), (cx + 42, top + 12)], fill=INK, width=3)
    draw.ellipse([cx - 5, top - 5, cx + 5, top + 5], fill=INK)
    for sgn in (-1, 1):
        px = cx + sgn * 42
        draw.line([(px, top + 12), (px - 19, y + h - 20)], fill=INK, width=2)
        draw.line([(px, top + 12), (px + 19, y + h - 20)], fill=INK, width=2)
        draw.arc([px - 21, y + h - 24, px + 21, y + h - 4], 0, 180, fill=INK,
                 width=3)
    draw.line([(cx - 24, y + h - 6), (cx + 24, y + h - 6)], fill=INK, width=3)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([22, 22, 1002, 1002], outline=INK, width=3)
    d.rectangle([30, 30, 994, 994], outline=INK, width=1)

    # ---- Masthead ----
    title_size = 86
    while d.textlength("THE WORLD TODAY", font=font(SERIF_B, title_size)) > 900:
        title_size -= 2
    centred(d, 512, 44, "THE WORLD TODAY", font(SERIF_B, title_size), INK)
    date = "SUNDAY 29 NOVEMBER 2026"
    df = font(SANS_B, 30)
    dw = d.textlength(date, font=df)
    rule(d, 64, 168, 512 - dw / 2 - 24)
    rule(d, 512 + dw / 2 + 24, 168, 960)
    d.text((512 - dw / 2, 152), date, font=df, fill=INK)
    centred(d, 512, 196, "The day's world news \u2014 in one image",
            font(SERIF_I, 22), GREY)
    rule(d, 56, 230, 968, width=4)

    # ---- Lead story: Spain ----
    kicker(d, 56, 244, "SPAIN DECIDES")
    draw_ballot_box(d, 56, 292, 220, 150)
    y = headline(d, 306, 276, "S\u00e1nchez concedes as right wins Spain",
                 42, 662, leading=4)
    para(d, 306, y + 8,
         "The conservative People's Party won 134 seats and the far-right "
         "Vox 53 \u2014 a combined majority in the 350-seat parliament. "
         "Prime Minister Pedro S\u00e1nchez conceded defeat, ending eight "
         "years of Socialist rule.",
         font(SERIF, 21), 662, INK, leading=5)
    rule(d, 56, 492, 968, width=2)

    # ---- Middle row ----
    # Left: Strait of Hormuz. Small mine icon at the right of the kicker.
    kicker(d, 56, 506, "STRAIT OF HORMUZ")
    draw_mine(d, 470, 522, 15)
    y = headline(d, 56, 540,
                 "US destroys Iranian mine drone as tanker fears grow",
                 29, 440, leading=4)
    para(d, 56, y + 4,
         "US forces destroyed an Iranian sea drone laying mines, the US "
         "military said, as Iran claimed a third tanker had struck a mine. "
         "President Trump warned Tehran of a \u201cvery traumatic\u201d outcome "
         "if nuclear talks fail.",
         font(SERIF, 18), 440, INK, leading=4)
    # Right: The Hague. Small scales icon at the right of the kicker.
    kicker(d, 528, 506, "THE HAGUE")
    draw_scales(d, 884, 506, 84, 34)
    y = headline(d, 528, 540, "Duterte goes on trial at the ICC",
                 29, 440, leading=4)
    para(d, 528, y + 4,
         "Former Philippine president Rodrigo Duterte went on trial at the "
         "International Criminal Court over alleged crimes against humanity "
         "linked to killings in his drug war.",
         font(SERIF, 18), 440, INK, leading=4)
    d.line([(512, 506), (512, 700)], fill=INK, width=1)
    rule(d, 56, 714, 968, width=2)

    # ---- Bottom row: three stories ----
    cols = [
        ("UKRAINE", "Six killed as drone war rages",
         "Attacks in Ukraine and Russia killed at least six people; Moscow "
         "said its forces downed more than 1,000 drones."),
        ("AFGHANISTAN", "School blast kills 10 children",
         "An explosion near a school in Kunar killed 10 people, mostly "
         "children, and wounded more than 110."),
        ("HEALTH", "Ebola deaths pass 6,000",
         "The Democratic Republic of Congo has recorded more than 6,000 "
         "deaths in its current Ebola outbreak, government data showed."),
    ]
    xs = [56, 360, 664]
    for (kick, head, body), x in zip(cols, xs):
        y = kicker(d, x, 728, kick, size=20)
        y = headline(d, x, y, head, 26, 288, leading=4)
        para(d, x, y + 2, body, font(SERIF, 17), 288, INK, leading=4)
    d.line([(344, 728), (344, 908)], fill=INK, width=1)
    d.line([(648, 728), (648, 908)], fill=INK, width=1)
    rule(d, 56, 920, 968, width=2)

    # ---- Also today strip + footer ----
    para(d, 56, 932,
         "ALSO TODAY \u2014 France beat South Africa 40\u201334 to win the "
         "first Nations Championship \u2022 Shenzhou-23 undocked with a "
         "Pakistani astronaut aboard \u2022 Albania protests, day two",
         font(SERIF, 17), 912, INK, leading=4)
    centred(d, 512, 978,
            "ALL STORIES FIRST REPORTED ON SUNDAY 29 NOVEMBER 2026",
            font(SANS, 13), GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
