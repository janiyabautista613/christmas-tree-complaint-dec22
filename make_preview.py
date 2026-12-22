#!/usr/bin/env python3
"""Render screenshots/preview.png: the tired tree and its one line."""

import math
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFont

from main import LINE

W, H = 1600, 900
OUT = os.path.join(os.path.dirname(__file__), "screenshots", "preview.png")
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def main():
    random.seed(1225)
    img = Image.new("RGB", (W, H), (16, 32, 38))  # deep teal night
    d = ImageDraw.Draw(img, "RGBA")

    # soft vignette glow behind the tree
    for r in range(520, 0, -20):
        a = int(26 * (1 - r / 520))
        d.ellipse([430 - r, 470 - r, 430 + r, 470 + r], fill=(255, 214, 130, a))

    # snow
    for _ in range(260):
        x, y, r = random.uniform(0, W), random.uniform(0, H), random.uniform(1, 3.4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(70, 200)))

    # floor
    d.rectangle([0, 790, W, H], fill=(10, 22, 26))
    d.ellipse([150, 768, 720, 828], fill=(255, 214, 130, 36))

    cx = 430
    # trunk + empty water bowl (the grievance, front and centre)
    d.rectangle([cx - 26, 700, cx + 26, 790], fill=(92, 58, 34))
    d.polygon([(cx - 110, 790), (cx + 110, 790), (cx + 78, 832), (cx - 78, 832)],
              fill=(150, 44, 44))
    d.ellipse([cx - 110, 776, cx + 110, 804], fill=(110, 30, 30))
    d.ellipse([cx - 92, 782, cx + 92, 798], fill=(60, 18, 18))  # dry: no water shine

    # layered drooping branches
    layers = [(640, 730), (560, 620), (470, 515), (375, 415), (275, 320), (180, 235)]
    for i, (width, y) in enumerate(layers):
        green = (24 + i * 6, 92 + i * 9, 52 + i * 5)
        d.polygon([(cx - width // 2, y), (cx + width // 2, y), (cx, y - 185)], fill=green)
        for _ in range(46):  # needle texture
            t = random.random()
            nx = cx + random.uniform(-width / 2, width / 2) * (1 - t * 0.55)
            ny = y - t * 165 + random.uniform(-6, 10)
            d.line([nx, ny, nx + random.uniform(-16, 16), ny + random.uniform(8, 20)],
                   fill=(16, 66, 38, 170), width=3)

    # blinking lights on a sagging string
    bulb_colors = [(255, 92, 92), (255, 205, 84), (110, 200, 255), (150, 255, 170), (255, 150, 220)]
    for row, (width, y) in enumerate(layers):
        pts = []
        for k in range(41):
            t = k / 40
            x = cx - width / 2 + 24 + t * (width - 48)
            sag = math.sin(t * math.pi * 3) * 13 + 16
            pts.append((x, y - 34 + sag - (1 - abs(t - 0.5) * 2) * 60))
        d.line(pts, fill=(20, 40, 30), width=3)
        for j, (x, yb) in enumerate(pts[::4]):
            c = bulb_colors[(row + j) % len(bulb_colors)]
            d.ellipse([x - 13, yb - 13, x + 13, yb + 13], fill=c + (60,))
            d.ellipse([x - 6, yb - 6, x + 6, yb + 6], fill=c + (255,))

    # ornaments, incl. Grandma's heavy glass angel (big, low, pulling a branch down)
    for _ in range(34):
        width, y = random.choice(layers[1:])
        x = cx + random.uniform(-width / 2 + 40, width / 2 - 40)
        oy = y - random.uniform(10, 110)
        r = random.uniform(10, 17)
        c = random.choice([(196, 48, 49), (232, 184, 75), (90, 150, 220), (220, 220, 230)])
        d.ellipse([x - r, oy - r, x + r, oy + r], fill=c)
        d.ellipse([x - r * 0.45, oy - r * 0.55, x - r * 0.05, oy - r * 0.15],
                  fill=(255, 255, 255, 190))
    ax, ay = cx + 205, 668  # the angel, dragging its branch
    d.line([cx + 120, 640, ax, ay - 30], fill=(16, 66, 38), width=9)
    d.ellipse([ax - 17, ay - 62, ax + 17, ay - 28], fill=(245, 222, 179))       # head
    d.polygon([(ax - 40, ay + 52), (ax + 40, ay + 52), (ax, ay - 30)],
              fill=(238, 240, 248))                                              # gown
    d.polygon([(ax - 8, ay - 18), (ax - 62, ay + 16), (ax - 10, ay + 30)],
              fill=(205, 218, 240))                                              # wings
    d.polygon([(ax + 8, ay - 18), (ax + 62, ay + 16), (ax + 10, ay + 30)],
              fill=(205, 218, 240))
    d.ellipse([ax - 22, ay - 82, ax + 22, ay - 66], outline=(255, 214, 90), width=5)  # halo

    # the crooked star, tilted hard
    sx, sy, tilt = cx + 26, 108, math.radians(24)
    star = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5 + tilt
        rad = 58 if k % 2 == 0 else 24
        star.append((sx + rad * math.cos(ang), sy + rad * math.sin(ang)))
    d.ellipse([sx - 78, sy - 78, sx + 78, sy + 78], fill=(255, 214, 90, 46))
    d.polygon(star, fill=(255, 205, 74), outline=(214, 158, 32))

    # tired eyes peeking from the branches
    for ex in (cx - 52, cx + 52):
        d.ellipse([ex - 21, 452, ex + 21, 486], fill=(250, 248, 240))
        d.ellipse([ex - 7, 462, ex + 7, 478], fill=(28, 28, 34))
        d.line([ex - 24, 448, ex + 24, 456], fill=(12, 44, 26), width=7)  # heavy lids

    # fallen needles + Santa's empty plate (the twist)
    for _ in range(60):
        x, y = cx + random.uniform(-330, 330), random.uniform(792, 852)
        d.line([x, y, x + random.uniform(-18, 18), y + random.uniform(-3, 3)],
               fill=(40, 110, 62), width=3)
    px, py = 1180, 848
    d.ellipse([px - 120, py - 26, px + 120, py + 30], fill=(232, 234, 238))
    d.ellipse([px - 88, py - 17, px + 88, py + 20], fill=(205, 209, 216))
    for _ in range(26):  # crumbs only
        x, y = px + random.uniform(-70, 70), py + random.uniform(-9, 11)
        d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(160, 108, 58))
    d.rectangle([px + 150, py - 58, px + 196, py + 18], fill=(210, 226, 238))  # empty milk glass
    d.rectangle([px + 150, py - 58, px + 196, py - 44], fill=(248, 250, 252))

    # text panel
    tx = 810
    d.text((tx, 92), "CHRISTMAS MORNING, 6 A.M.", font=font(SANS, 30), fill=(255, 205, 110))
    d.text((tx, 140), "The tree finally speaks:", font=font(SERIF_I, 40), fill=(226, 236, 232))
    wrapped = textwrap.wrap(LINE, width=27)
    y = 205
    for part in wrapped:
        d.text((tx, y), part, font=font(SERIF, 43), fill=(250, 248, 238))
        y += 56
    d.line([tx, y + 18, tx + 640, y + 18], fill=(255, 205, 110), width=3)
    d.text((tx, y + 42), f"One line · {len(LINE)} / 200 characters",
           font=font(SANS, 30), fill=(170, 205, 196))
    d.text((tx, y + 92), "Crooked star · lights · Grandma's angel · empty bowl",
           font=font(SANS, 23), fill=(140, 175, 168))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT)
    print(f"saved {OUT} ({W}x{H}), line {len(LINE)} chars")


if __name__ == "__main__":
    main()
