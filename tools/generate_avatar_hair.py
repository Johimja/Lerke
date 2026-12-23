#!/usr/bin/env python3
"""Generate media/avatar_hair.png

Spec: 1024x1280, 4 cols x 5 rows, 256x256/tile, white-on-transparent silhouettes.
Hair is rendered BEHIND the face layer (so only the part outside the head
silhouette shows), same tile grid and anchors as avatar_faceshapes.png.
Style names are not gender restrictions.

Run from repo root:  python3 tools/generate_avatar_hair.py
"""
import math
import os
from PIL import Image, ImageDraw

COLS, ROWS, TILE = 4, 5, 256
W, H = COLS * TILE, ROWS * TILE
WHITE = (255, 255, 255, 255)
CX, TOP, L, R, BOT = 128, 55, 63, 193, 210


def mass(d, top=TOP - 14, l=L - 10, r=R + 10, bottom=130):
    """Hair cap around the upper head."""
    d.ellipse([l, top, r, top + (bottom - top) * 1.5], fill=WHITE)


def draw_none(d): pass
def draw_short(d): mass(d, TOP - 8, L - 4, R + 4, 105)
def draw_buzz(d): mass(d, TOP - 3, L - 1, R + 1, 95)
def draw_bob(d):
    mass(d, TOP - 12, L - 12, R + 12, 120)
    d.rounded_rectangle([L - 14, 100, L + 12, 175], 10, fill=WHITE)
    d.rounded_rectangle([R - 12, 100, R + 14, 175], 10, fill=WHITE)
def draw_long(d):
    mass(d, TOP - 14, L - 12, R + 12, 125)
    d.rounded_rectangle([L - 16, 100, L + 14, 235], 14, fill=WHITE)
    d.rounded_rectangle([R - 14, 100, R + 16, 235], 14, fill=WHITE)
def draw_ponytail(d):
    mass(d, TOP - 8, L - 5, R + 5, 110)
    d.ellipse([R - 5, 70, R + 45, 120], fill=WHITE)
    d.polygon([(R + 5, 100), (R + 50, 110), (R + 40, 200), (R + 20, 215), (R + 12, 140)], fill=WHITE)
def draw_braids(d):
    mass(d, TOP - 10, L - 8, R + 8, 115)
    for sx in (-1, 1):
        x = CX + sx * 78
        for i in range(5):
            d.ellipse([x - 13, 110 + i * 24, x + 13, 136 + i * 24], fill=WHITE)
def draw_afro(d): d.ellipse([L - 38, 8, R + 38, 160], fill=WHITE)
def draw_curly(d):
    for i in range(9):
        a = math.pi + i * math.pi / 8
        d.ellipse([CX + 78 * math.cos(a) - 24, 105 + 80 * math.sin(a) - 24,
                   CX + 78 * math.cos(a) + 24, 105 + 80 * math.sin(a) + 24], fill=WHITE)
    mass(d, TOP - 8, L, R, 100)
def draw_spiky(d):
    mass(d, TOP - 4, L - 2, R + 2, 100)
    for i in range(7):
        x = L + 6 + i * 20
        d.polygon([(x - 11, TOP + 8), (x, 6 + abs(i - 3) * 8), (x + 11, TOP + 8)], fill=WHITE)
def draw_mohawk(d):
    mass(d, TOP - 2, L + 15, R - 15, 95)
    d.polygon([(CX - 16, TOP + 15), (CX - 10, 12), (CX, 22), (CX + 10, 8), (CX + 16, TOP + 15)], fill=WHITE)
def draw_bun(d):
    mass(d, TOP - 8, L - 4, R + 4, 105)
    d.ellipse([CX - 28, 8, CX + 28, 64], fill=WHITE)
def draw_pigtails(d):
    mass(d, TOP - 8, L - 4, R + 4, 105)
    for sx in (-1, 1):
        x = CX + sx * 85
        d.ellipse([x - 20, 95, x + 20, 135], fill=WHITE)
        d.polygon([(x - 14, 125), (x + 14, 125), (x + sx * 10, 195)], fill=WHITE)
def draw_topknot(d):
    mass(d, TOP - 4, L - 2, R + 2, 100)
    d.ellipse([CX - 16, 14, CX + 16, 46], fill=WHITE)
    d.rectangle([CX - 8, 40, CX + 8, TOP + 6], fill=WHITE)
def draw_bangs(d):
    mass(d, TOP - 12, L - 10, R + 10, 118)
    d.rectangle([L - 6, TOP, R + 6, TOP + 30], fill=WHITE)
def draw_sidepart(d):
    mass(d, TOP - 10, L - 6, R + 6, 112)
    d.polygon([(L - 6, TOP + 10), (R + 6, TOP - 10), (R + 6, TOP + 35), (L + 40, TOP + 40)], fill=WHITE)
def draw_pompadour(d):
    mass(d, TOP - 8, L - 4, R + 4, 105)
    d.rounded_rectangle([L + 5, 10, R + 20, TOP + 20], 30, fill=WHITE)
def draw_wild(d):
    mass(d, TOP - 12, L - 14, R + 14, 120)
    for i in range(10):
        a = math.pi * (1.0 + i / 9.0)
        x, y = CX + 82 * math.cos(a), 110 + 90 * math.sin(a)
        d.line([(x, y), (CX + 125 * math.cos(a), 110 + 125 * math.sin(a) - 4)], fill=WHITE, width=14)
def draw_bowl(d):
    mass(d, TOP - 8, L - 12, R + 12, 125)
    d.rectangle([L - 10, 90, R + 10, 125], fill=WHITE)
def draw_cloud(d):
    for cx, cy, r in [(70, 60, 34), (128, 36, 40), (186, 60, 34), (48, 100, 26), (208, 100, 26)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE)
    mass(d, TOP - 4, L, R, 100)
def draw_waves(d):
    mass(d, TOP - 10, L - 8, R + 8, 115)
    for sx in (-1, 1):
        x = CX + sx * 80
        for i in range(4):
            d.ellipse([x - 16 + (8 if i % 2 else -8), 105 + i * 28, x + 16 + (8 if i % 2 else -8), 137 + i * 28], fill=WHITE)

HAIR = [
    (0, 0, 'hair_none', 'Ingen', draw_none),
    (1, 0, 'hair_short', 'Kort', draw_short),
    (2, 0, 'hair_buzz', 'Snauet', draw_buzz),
    (3, 0, 'hair_bob', 'Bob', draw_bob),
    (0, 1, 'hair_long', 'Langt', draw_long),
    (1, 1, 'hair_ponytail', 'Hestehale', draw_ponytail),
    (2, 1, 'hair_braids', 'Fletter', draw_braids),
    (3, 1, 'hair_afro', 'Afro', draw_afro),
    (0, 2, 'hair_curly', 'Krøller', draw_curly),
    (1, 2, 'hair_spiky', 'Piggete', draw_spiky),
    (2, 2, 'hair_mohawk', 'Hanekam', draw_mohawk),
    (3, 2, 'hair_bun', 'Knute', draw_bun),
    (0, 3, 'hair_pigtails', 'Tutter', draw_pigtails),
    (1, 3, 'hair_topknot', 'Toppknute', draw_topknot),
    (2, 3, 'hair_bangs', 'Pannelugg', draw_bangs),
    (3, 3, 'hair_sidepart', 'Sideskill', draw_sidepart),
    (0, 4, 'hair_pompadour', 'Tupé', draw_pompadour),
    (1, 4, 'hair_wild', 'Villt', draw_wild),
    (2, 4, 'hair_bowl', 'Mansjettsveis', draw_bowl),
    (3, 4, 'hair_cloud', 'Hårsky', draw_cloud),
]


def generate(out_path):
    sheet = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for col, row, key, label, fn in HAIR:
        tile = Image.new('RGBA', (TILE, TILE), (0, 0, 0, 0))
        fn(ImageDraw.Draw(tile))
        sheet.paste(tile, (col * TILE, row * TILE))
    sheet.save(out_path)
    print(f"Saved {W}x{H} PNG -> {out_path} ({len(HAIR)} styles)")


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    generate(os.path.join(root, 'media', 'avatar_hair.png'))
