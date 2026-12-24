#!/usr/bin/env python3
"""Generate media/avatar_eyes.png

Spec: 1024x1280, 4 cols x 5 rows, 256x256/tile, transparent background.
Eyes/glasses are drawn in dark ink (faces are white/tinted) and rendered ABOVE
the face layer, centred on the same anchors as avatar_faceshapes.png
(eye line y=120, eyes at x=100 / x=156).

Run from repo root:  python3 tools/generate_avatar_eyes.py
"""
import math
import os
from PIL import Image, ImageDraw

COLS, ROWS, TILE = 4, 5, 256
W, H = COLS * TILE, ROWS * TILE
INK = (38, 42, 60, 255)
RED = (225, 70, 100, 255)
GLASS = (120, 190, 230, 150)
CY, LX, RX = 120, 100, 156


def eye(d, x, y=CY, r=9, fill=INK):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def draw_none(d): pass
def draw_dots(d):
    for x in (LX, RX): eye(d, x, r=7)
def draw_round(d):
    for x in (LX, RX):
        eye(d, x, r=11)
        d.ellipse([x - 5, CY - 8, x + 1, CY - 2], fill=(255, 255, 255, 255))
def draw_big(d):
    for x in (LX, RX):
        d.ellipse([x - 16, CY - 16, x + 16, CY + 16], fill=(255, 255, 255, 255), outline=INK, width=4)
        eye(d, x, r=8)
def draw_sleepy(d):
    for x in (LX, RX):
        d.arc([x - 14, CY - 10, x + 14, CY + 14], 10, 170, fill=INK, width=5)
def draw_happy(d):
    for x in (LX, RX):
        d.arc([x - 14, CY - 6, x + 14, CY + 22], 190, 350, fill=INK, width=5)
def draw_wink(d):
    eye(d, LX, r=9)
    d.arc([RX - 14, CY - 6, RX + 14, CY + 22], 190, 350, fill=INK, width=5)
def draw_glasses_round(d):
    for x in (LX, RX):
        d.ellipse([x - 20, CY - 20, x + 20, CY + 20], outline=INK, width=5, fill=GLASS)
        eye(d, x, r=5)
    d.line([(LX + 20, CY), (RX - 20, CY)], fill=INK, width=5)
    d.line([(LX - 20, CY - 4), (LX - 34, CY - 10)], fill=INK, width=4)
    d.line([(RX + 20, CY - 4), (RX + 34, CY - 10)], fill=INK, width=4)
def draw_glasses_square(d):
    for x in (LX, RX):
        d.rounded_rectangle([x - 20, CY - 16, x + 20, CY + 16], 4, outline=INK, width=5, fill=GLASS)
        eye(d, x, r=5)
    d.line([(LX + 20, CY - 4), (RX - 20, CY - 4)], fill=INK, width=5)
def draw_sunglasses(d):
    for x in (LX, RX):
        d.rounded_rectangle([x - 22, CY - 14, x + 22, CY + 16], 10, fill=INK)
    d.line([(LX + 22, CY - 6), (RX - 22, CY - 6)], fill=INK, width=5)
    d.line([(LX - 22, CY - 6), (LX - 36, CY - 12)], fill=INK, width=4)
    d.line([(RX + 22, CY - 6), (RX + 36, CY - 12)], fill=INK, width=4)
def _star(d, cx, cy, ro, ri, fill, outline=None):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = ro if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline)
def draw_star_glasses(d):
    for x in (LX, RX): _star(d, x, CY, 26, 12, INK)
    d.line([(LX + 12, CY), (RX - 12, CY)], fill=INK, width=4)
def draw_monocle(d):
    d.ellipse([RX - 20, CY - 20, RX + 20, CY + 20], outline=(200, 160, 40, 255), width=5, fill=(255, 255, 255, 90))
    d.line([(RX + 14, CY + 17), (RX + 24, CY + 70)], fill=(200, 160, 40, 255), width=3)
    eye(d, LX, r=8)
    eye(d, RX, r=6)
def draw_heart_eyes(d):
    for x in (LX, RX):
        d.ellipse([x - 14, CY - 12, x, CY + 2], fill=RED)
        d.ellipse([x, CY - 12, x + 14, CY + 2], fill=RED)
        d.polygon([(x - 14, CY - 3), (x + 14, CY - 3), (x, CY + 16)], fill=RED)
def draw_cateye(d):
    for sx, x in ((-1, LX), (1, RX)):
        eye(d, x, r=8)
        d.line([(x + 10 * sx, CY - 4), (x + 22 * sx, CY - 14)], fill=INK, width=5)
def draw_goggles(d):
    for x in (LX, RX):
        d.ellipse([x - 22, CY - 22, x + 22, CY + 22], outline=(230, 140, 40, 255), width=7, fill=GLASS)
    d.line([(LX + 22, CY), (RX - 22, CY)], fill=(230, 140, 40, 255), width=7)
    d.line([(LX - 22, CY), (LX - 50, CY)], fill=INK, width=6)
    d.line([(RX + 22, CY), (RX + 50, CY)], fill=INK, width=6)
def draw_eyepatch(d):
    eye(d, RX, r=8)
    d.ellipse([LX - 18, CY - 16, LX + 18, CY + 20], fill=INK)
    d.line([(LX - 10, CY - 12), (LX - 50, CY - 40)], fill=INK, width=3)
    d.line([(LX + 10, CY - 12), (RX + 40, CY - 38)], fill=INK, width=3)
def draw_cyclops(d):
    d.ellipse([128 - 28, CY - 28, 128 + 28, CY + 28], fill=(255, 255, 255, 255), outline=INK, width=5)
    eye(d, 128, r=14)
    d.ellipse([128 - 7, CY - 12, 128 - 1, CY - 6], fill=(255, 255, 255, 255))
def draw_surprised(d):
    for x in (LX, RX):
        d.ellipse([x - 13, CY - 13, x + 13, CY + 13], fill=(255, 255, 255, 255), outline=INK, width=4)
        eye(d, x, r=4)
    d.arc([LX - 16, CY - 38, LX + 16, CY - 22], 200, 340, fill=INK, width=4)
    d.arc([RX - 16, CY - 38, RX + 16, CY - 22], 200, 340, fill=INK, width=4)
def draw_angry(d):
    for sx, x in ((-1, LX), (1, RX)):
        eye(d, x, y=CY + 2, r=8)
        d.line([(x - 16 * sx, CY - 10), (x + 16 * sx, CY - 24)], fill=INK, width=6)
def draw_dizzy(d):
    for x in (LX, RX):
        d.line([(x - 10, CY - 10), (x + 10, CY + 10)], fill=INK, width=5)
        d.line([(x - 10, CY + 10), (x + 10, CY - 10)], fill=INK, width=5)
def draw_lashes(d):
    for sx, x in ((-1, LX), (1, RX)):
        eye(d, x, r=9)
        d.ellipse([x - 5, CY - 7, x, CY - 2], fill=(255, 255, 255, 255))
        for a in (200, 225, 250) if sx < 0 else (290, 315, 340):
            r = math.radians(a)
            d.line([(x + 10 * math.cos(r), CY + 10 * math.sin(r)), (x + 20 * math.cos(r), CY + 20 * math.sin(r))], fill=INK, width=3)

EYES = [
    (0, 0, 'eyes_none', 'Ingen', draw_none),
    (1, 0, 'eyes_dots', 'Prikker', draw_dots),
    (2, 0, 'eyes_round', 'Runde', draw_round),
    (3, 0, 'eyes_big', 'Store', draw_big),
    (0, 1, 'eyes_sleepy', 'Søvnig', draw_sleepy),
    (1, 1, 'eyes_happy', 'Glad', draw_happy),
    (2, 1, 'eyes_wink', 'Blunk', draw_wink),
    (3, 1, 'eyes_glasses_round', 'Runde briller', draw_glasses_round),
    (0, 2, 'eyes_glasses_square', 'Firkantbriller', draw_glasses_square),
    (1, 2, 'eyes_sunglasses', 'Solbriller', draw_sunglasses),
    (2, 2, 'eyes_star_glasses', 'Stjernebriller', draw_star_glasses),
    (3, 2, 'eyes_monocle', 'Monokkel', draw_monocle),
    (0, 3, 'eyes_hearts', 'Hjerteøyne', draw_heart_eyes),
    (1, 3, 'eyes_cateye', 'Kattøyne', draw_cateye),
    (2, 3, 'eyes_goggles', 'Beskyttelsesbriller', draw_goggles),
    (3, 3, 'eyes_eyepatch', 'Øyelapp', draw_eyepatch),
    (0, 4, 'eyes_cyclops', 'Kyklops', draw_cyclops),
    (1, 4, 'eyes_surprised', 'Overrasket', draw_surprised),
    (2, 4, 'eyes_angry', 'Sint', draw_angry),
    (3, 4, 'eyes_dizzy', 'Svimmel', draw_dizzy),
]


def generate(out_path):
    sheet = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for col, row, key, label, fn in EYES:
        tile = Image.new('RGBA', (TILE, TILE), (0, 0, 0, 0))
        fn(ImageDraw.Draw(tile))
        sheet.paste(tile, (col * TILE, row * TILE))
    sheet.save(out_path)
    print(f"Saved {W}x{H} PNG -> {out_path} ({len(EYES)} styles)")


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    generate(os.path.join(root, 'media', 'avatar_eyes.png'))
