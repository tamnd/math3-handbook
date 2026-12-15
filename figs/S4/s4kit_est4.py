"""Helpers for the figures of S4, Chapter 11 (Estimate first, then compute). It has no @figure, so it draws nothing
by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    child, tex, line, dot, hop   children, numbers in TeX and number lines (from s4kit_mil)
    calculator                   a pocket calculator with a number on its screen
    card                         a card with a number or a sum on it
    rect                         a rectangle with a fill and a label in the middle
    written                      a written column sum or product, digit by digit on squared paper

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import child, dot, hop, line, tex  # noqa: E402,F401
from s4kit_front import FILL, LIGHT, LINE, THIN  # noqa: E402,F401

from mhb.figlib import tint  # noqa: E402


def calculator(c, x, y, shown, w=0.8, h=1.1):
    """A calculator with its lower left corner at (x, y): a screen that shows `shown`, and 4 rows of 3 keys."""
    c.rounded_rect(x, y, x + w, y + h, 0.08, color="ink", width=LINE, fill=tint("accent", 0.7))
    c.rounded_rect(x + 0.08, y + h - 0.34, x + w - 0.08, y + h - 0.08, 0.03, color="ink", width=THIN, fill="white")
    c.label((x + w - 0.12, y + h - 0.21), shown, pos="left", size="small", gap=0.5)
    kw, kh = (w - 0.16) / 3, (h - 0.5) / 4
    for r in range(4):
        for k in range(3):
            kx, ky = x + 0.08 + k * kw, y + 0.06 + r * kh
            c.rounded_rect(kx + 0.02, ky + 0.02, kx + kw - 0.02, ky + kh - 0.02, 0.02, color="ink", width=0.3,
                           fill="white")


def card(c, x, y, text, w=1.2, h=0.6, fill=None, size="large"):
    """A card with its lower left corner at (x, y) and `text` (TeX) in the middle."""
    c.rounded_rect(x, y, x + w, y + h, 0.07, color="ink", width=THIN, fill=fill or LIGHT)
    c.label((x + w / 2, y + h / 2), text, pos="center", size=size)


def rect(c, x0, y0, x1, y1, fill=None, label=None, size="normalsize", dash="solid", width=THIN):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=width, fill=fill, dash=dash)
    if label:
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), label, pos="center", size=size)


def written(c, rows, at=(0.0, 0.0), k=5, cell=0.3, rules=(), marks=None, size="normalsize", color_rows=()):
    """A written sum or product on squared paper: rows of digit strings, right aligned in k columns, top down. A
    row may start with an operation sign. rules holds the indices of rows that get a line under them. Rows in
    color_rows are drawn in the accent. Gives back the right edge."""
    x0, y0 = at
    n = len(rows)
    for i in range(n + 1):
        c.segment((x0, y0 - i * cell), (x0 + k * cell, y0 - i * cell), color=tint("muted", 0.7), width=0.25)
    for j in range(k + 1):
        c.segment((x0 + j * cell, y0), (x0 + j * cell, y0 - n * cell), color=tint("muted", 0.7), width=0.25)
    for i, row in enumerate(rows):
        s = row.rjust(k)
        for j, ch in enumerate(s):
            if ch != " ":
                c.label((x0 + (j + 0.5) * cell, y0 - (i + 0.5) * cell), "\\times" if ch == "x" else
                        ("+" if ch == "+" else ch), pos="center", size=size,
                        color="accent" if i in color_rows else "ink")
        if i in rules:
            c.segment((x0, y0 - (i + 1) * cell), (x0 + k * cell, y0 - (i + 1) * cell), color="ink", width=0.8)
    return x0 + k * cell
