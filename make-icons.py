#!/usr/bin/env python3
"""Draw the Quanti icon and the link-preview image.

No network, no external files. Needs Pillow (pip install pillow).

    python3 make-icons.py

Writes assets/icon.png (512x512) and assets/og.png (1200x630).
"""

import os

from PIL import Image, ImageDraw, ImageFont

INK = (20, 22, 26)
WHITE = (255, 255, 255)
GREY = (214, 219, 228)
FAINT = (138, 146, 160)
ACCENT = (47, 107, 255)

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "DejaVuSans-Bold.ttf",
]

FONT_REGULAR = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "DejaVuSans.ttf",
]

ACCENT_CELL = (1, 0)


def load_font(size, bold=True):
    for path in (FONT_CANDIDATES if bold else FONT_REGULAR):
        try:
            return ImageFont.truetype(path, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default()


def draw_grid(draw, width, top, cell, gap, cols=5, rows=2):
    grid_w = cols * cell + (cols - 1) * gap
    left = (width - grid_w) // 2
    radius = int(cell * 0.24)
    for row in range(rows):
        for col in range(cols):
            x = left + col * (cell + gap)
            y = top + row * (cell + gap)
            fill = ACCENT if (row, col) == ACCENT_CELL else WHITE
            draw.rounded_rectangle([x, y, x + cell, y + cell], radius=radius, fill=fill)
    return grid_w, rows * cell + (rows - 1) * gap


def draw_tracked(draw, text, font, fill, width, top, tracking):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (width - total) / 2
    for ch, w in zip(text, widths):
        draw.text((x, top), ch, font=font, fill=fill)
        x += w + tracking
    return total


def make_icon(path, size=512, scale=4):
    big = size * scale
    img = Image.new("RGB", (big, big), INK)
    draw = ImageDraw.Draw(img)

    cell = int(52 * scale)
    gap = int(18 * scale)
    top = int(big * 0.28)
    _, grid_h = draw_grid(draw, big, top, cell, gap)

    font = load_font(int(44 * scale))
    text_top = top + grid_h + int(58 * scale)
    draw_tracked(draw, "QUANTI", font, WHITE, big, text_top, int(12 * scale))

    img.resize((size, size), Image.LANCZOS).save(path, optimize=True)


def make_og(path, width=1200, height=630, scale=2):
    big_w, big_h = width * scale, height * scale
    img = Image.new("RGB", (big_w, big_h), INK)
    draw = ImageDraw.Draw(img)

    cell = int(34 * scale)
    gap = int(12 * scale)
    top = int(big_h * 0.26)
    _, grid_h = draw_grid(draw, big_w, top, cell, gap)

    name_top = top + grid_h + int(26 * scale)
    draw_tracked(draw, "QUANTI", load_font(int(30 * scale)), WHITE, big_w, name_top, int(11 * scale))

    line = "Thirty small tools that run on your Mac."
    font = load_font(int(44 * scale), bold=False)
    w = draw.textlength(line, font=font)
    draw.text(((big_w - w) / 2, int(big_h * 0.55)), line, font=font, fill=GREY)

    sub = "School work, AI agents, Blender. No account, no key."
    font2 = load_font(int(24 * scale), bold=False)
    w2 = draw.textlength(sub, font=font2)
    draw.text(((big_w - w2) / 2, int(big_h * 0.67)), sub, font=font2, fill=FAINT)

    img.resize((width, height), Image.LANCZOS).save(path, optimize=True)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "assets")
    os.makedirs(out, exist_ok=True)
    make_icon(os.path.join(out, "icon.png"))
    make_og(os.path.join(out, "og.png"))
    print("wrote", os.path.join(out, "icon.png"))
    print("wrote", os.path.join(out, "og.png"))
