#!/usr/bin/env python3
"""Draw the extra gallery images for the Product Hunt listing.

    python3 make-gallery.py

Writes assets/gallery-2.png (the rules the tools share) and
assets/gallery-3.png (real plaincheck output in a terminal window).
Needs Pillow: pip install pillow
"""

import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "assets")

W, H = 1270, 760
BG = (247, 248, 250)
INK = (20, 22, 26)
GREY = (95, 100, 108)
LINE = (224, 226, 231)
ACCENT = (47, 107, 255)

SANS = "/System/Library/Fonts/Supplemental/Arial.ttf"
SANS_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
MONO = "/System/Library/Fonts/Menlo.ttc"
MONO_FALLBACK = "/System/Library/Fonts/Supplemental/Courier New.ttf"


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words = text.split()
    lines = []
    line = ""
    for word in words:
        test = word if not line else line + " " + word
        if draw.textlength(test, font=fnt) <= width:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def hero():
    """The first gallery image: the page title and six of the thirty tools."""
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    bold = font(SANS_BOLD, 44)
    body = font(SANS, 23)
    small = font(SANS, 17)
    label = font(SANS_BOLD, 17)
    card_name = font(MONO, 21)
    card_body = font(SANS, 16)

    x = 80
    d.text((x, 62), "QUANTI", font=label, fill=ACCENT)
    d.text((x, 96), "Thirty small tools that run on your Mac.", font=bold, fill=INK)
    d.text((x, 168), "School work, AI agents, Blender and writing. One file each.",
           font=body, fill=GREY)
    d.text((x, 200), "No account. No key. Each repo builds a Mac app.",
           font=body, fill=GREY)

    cards = [
        ("classboard", "Outlook and Teams calendar\ninto a weekly study plan."),
        ("agentbus", "A local message bus so\nyour agents can talk."),
        ("blenderfarm", "Render many .blend files,\nand resume where you stopped."),
        ("focusdesk", "A focus timer and task list\nthat stays on your Mac."),
        ("mcpcheck", "Test an MCP server and list\nits tools, with no client."),
        ("comfybatch", "Batch image generation\nthrough a local ComfyUI."),
    ]
    cw, ch, gap = 350, 176, 20
    top = 262
    for i, (name, pitch) in enumerate(cards):
        col, row = i % 3, i // 3
        cx = x + col * (cw + gap)
        cy = top + row * (ch + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=14,
                            fill=(255, 255, 255), outline=LINE, width=2)
        d.text((cx + 22, cy + 22), name, font=card_name, fill=INK)
        yy = cy + 62
        for line in pitch.split("\n"):
            d.text((cx + 22, yy), line, font=card_body, fill=GREY)
            yy += 24
        d.text((cx + 22, cy + ch - 34), "macOS app", font=small, fill=ACCENT)

    d.line([x, H - 74, W - x, H - 74], fill=LINE, width=2)
    d.text((x, H - 54), "quantico-code.github.io/quanti-tools", font=small, fill=INK)
    right = "30 repos  ·  free for personal use"
    d.text((W - x - d.textlength(right, font=small), H - 54), right,
           font=small, fill=GREY)

    im.save(os.path.join(OUT, "gallery-1.png"), optimize=True)


def rules_card():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    bold = font(SANS_BOLD, 46)
    body = font(SANS, 25)
    small = font(SANS, 19)
    label = font(SANS_BOLD, 17)

    x = 90
    d.text((x, 96), "QUANTI", font=label, fill=ACCENT)
    d.text((x, 140), "What they have in common", font=bold, fill=INK)

    bullets = [
        "One Python file. Download it and run it. No install step for the tool itself.",
        "No account, no API key, no telemetry. The two tools that use the network say so.",
        "A local model is optional. If you have Ollama, the tool uses it. "
        "If not, it says so and keeps working where it can.",
        "Free for people. Commercial use needs a written licence and the credit terms.",
    ]
    y = 250
    for text in bullets:
        d.ellipse([x + 2, y + 12, x + 12, y + 22], fill=ACCENT)
        for line in wrap(d, text, body, W - 2 * x - 40):
            d.text((x + 34, y), line, font=body, fill=INK)
            y += 38
        y += 26

    d.line([x, H - 150, W - x, H - 150], fill=LINE, width=2)
    d.text((x, H - 122), "Quanti  ·  founded by Lucas Owen", font=small, fill=INK)
    d.text(
        (x, H - 82),
        "Each tool is under The No-Selling Licence v1.0. Free for personal use, study, teaching and research.",
        font=small,
        fill=GREY,
    )
    d.text((x, H - 54), "Commercial use is not allowed without a written licence.", font=small, fill=GREY)

    im.save(os.path.join(OUT, "gallery-2.png"), optimize=True)


def plaincheck_output():
    """Run plaincheck on a sample file and return its real output lines."""
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "sample.txt"), "w", encoding="utf-8") as fh:
            fh.write(
                "Our best-in-class solution leverages cutting-edge synergies to facilitate "
                "the optimisation of your workflows. It was decided by the team that the "
                "deployment of the new system should be undertaken only after the completion "
                "of a comprehensive review of all of the relevant documentation that has been "
                "prepared by the various stakeholders.\n"
            )
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "projects", "plaincheck", "plaincheck.py"),
             "sample.txt", "--rules-only"],
            cwd=tmp,
            capture_output=True,
            text=True,
        )
    return [line for line in (proc.stdout or proc.stderr).splitlines() if line.strip()]


def terminal():
    lines = plaincheck_output()
    im = Image.new("RGB", (W, H), (20, 22, 26))
    d = ImageDraw.Draw(im)
    mono = font(MONO, 16)
    mono_bold = font(MONO, 16, index=1) if os.path.exists(MONO) else mono
    title = font(SANS, 17)

    d.rectangle([0, 0, W, 52], fill=(31, 34, 40))
    for i, colour in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([24 + i * 26, 18, 40 + i * 26, 34], fill=colour)
    d.text((120, 16), "plaincheck  sample.txt  --rules-only", font=title, fill=(160, 166, 176))
    d.text((W - 210, 16), "no network  ·  no key", font=title, fill=(110, 116, 126))

    y = 84
    for line in lines:
        # "sample.txt:1:5: PC004 jargon: 'best-in-class' -> best"
        head, sep, rest = line.partition(": ")
        if sep and rest[:2] == "PC":
            code, sep2, tail = rest.partition(" ")
            d.text((40, y), head + ": ", font=mono, fill=(120, 126, 136))
            d.text((40 + d.textlength(head + ": ", font=mono), y), code, font=mono_bold, fill=(255, 189, 46))
            d.text((40 + d.textlength(head + ": " + code, font=mono), y), sep2 + tail, font=mono, fill=(226, 229, 234))
        else:
            d.text((40, y), line, font=mono, fill=(150, 156, 166))
        y += 29
        if y > H - 80:
            break

    d.text((40, H - 56), "$ ", font=mono, fill=(120, 126, 136))
    d.rectangle([40 + d.textlength("$ ", font=mono), H - 52, 52 + d.textlength("$ ", font=mono), H - 30], fill=(200, 205, 212))

    im.save(os.path.join(OUT, "gallery-3.png"), optimize=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    hero()
    rules_card()
    terminal()
    for name in ("gallery-1.png", "gallery-2.png", "gallery-3.png"):
        path = os.path.join(OUT, name)
        print(name, Image.open(path).size, os.path.getsize(path) // 1024, "KB")
