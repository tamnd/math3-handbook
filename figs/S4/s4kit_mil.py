"""Helpers for the figures of S4, Chapter 1 (How big is a thousand? How big is a million?). It has no @figure, so it
draws nothing by itself, and its name does not start with _, so a change here draws again only the figures that
import it.

    box, cube, rod, flat, big_cube   base ten blocks seen from the front, the top and the side (from s4kit_front)
    blocks                           a number as big cubes, flats, rods and small cubes in a row
    line                             a number line with long and short ticks, which gives back the map from a number to x
    hop, dot                         a hop over a number line, and a dot with its number
    child                            Lan, Ben and Kim, as in S2 and S3
    tex                              a whole number in TeX, with thin spaces between groups of three from five digits

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey.
"""

from __future__ import annotations

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_front import DX, DY, FILL, LIGHT, LINE, THIN, big_cube, box, cube, flat, rod, width  # noqa: E402,F401

from mhb.figlib import tint  # noqa: E402

GAP = 0.22


def tex(n: int) -> str:
    """n as the book writes it: 4752 plain, 25000 as 25\\,000, 3040500 as 3\\,040\\,500."""
    s = str(n)
    if len(s) < 5:
        return s
    out = []
    while s:
        out.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join(out)


def blocks(c, thousands=0, hundreds=0, tens=0, ones=0, at=(0.0, 0.0), u=0.1, gap=GAP, stack=5):
    """thousands big cubes, hundreds flats, tens rods and ones small cubes, left to right. Flats and big cubes stand
    one behind the other in piles of `stack` at most; rods stand side by side and cubes in a column of 5. Gives back
    the right edge."""
    x, y = at
    ox, oy = DX * u, DY * u
    for k in range(thousands):                              # big cubes in a row, bottom left first
        big_cube(c, x, y, u)
        x += width(10 * u, 10 * u) + gap * 0.6
    if thousands:
        x += gap
    n = hundreds
    while n > 0:                                            # piles of flats
        m = min(n, stack)
        for j in range(m - 1, -1, -1):
            box(c, x + j * ox * 1.6, y + j * oy * 1.6, 10 * u, 10 * u, u, cells=(10, 10, 1), u=u)
        x += 10 * u + (m - 1) * ox * 1.6 + ox + gap * 0.6
        n -= m
    if hundreds:
        x += gap
    for k in range(tens):
        rod(c, x, y, u)
        x += u + ox + 0.06
    if tens:
        x += gap
    for k in range(ones):
        cube(c, x + (k // 5) * (u + ox + 0.06), y + (k % 5) * (u + 0.08), u)
    if ones:
        x += ((ones - 1) // 5 + 1) * (u + ox + 0.06)
    return x


def line(c, a, b, step, scale, y=0.0, x0=0.0, small=None, labels=True, size="normalsize", fmt=tex, every=1,
         over=0.3):
    """A number line from a to b: a long tick at each multiple of step (with its number at every `every`-th tick) and
    a short tick at each multiple of small. scale is the length on the page of one unit. Gives back the map X."""
    def X(v):
        return x0 + (v - a) * scale

    c.path([(X(a) - over, y), (X(b) + over, y)], color="ink", width=0.6, arrow="<->")
    if small:
        for v in range(a, b + 1, small):
            if (v - a) % step:
                c.segment((X(v), y - 0.09), (X(v), y + 0.09), color="ink", width=0.4)
    for i, v in enumerate(range(a, b + 1, step)):
        c.segment((X(v), y - 0.17), (X(v), y + 0.17), color="ink", width=0.7)
        if labels and i % every == 0:
            c.label((X(v), y - 0.2), fmt(v), pos="below", size=size, gap=1.5)
    return X


def hop(c, xa, xb, y=0.0, label="", height=None, below=False, size="normalsize", color="accent"):
    """A hop over a number line from xa to xb: an arc with an arrow tip and its label in the middle."""
    s = -1 if below else 1
    hh = height if height is not None else min(1.0, 0.35 + 0.1 * abs(xb - xa))
    t = np.linspace(0, 1, 41)
    pts = np.stack([xa + (xb - xa) * t, y + s * 4 * hh * t * (1 - t)], axis=1)
    c.path(pts[1:-1], color=color, width=1.0, arrow="->")
    if label:
        c.label(((xa + xb) / 2, y + s * hh), label, pos="below" if below else "above", size=size, color=color,
                gap=1.2)


def dot(c, x, y=0.0, label=None, pos="above", size="normalsize", hollow=False):
    c.circle((x, y), 0.09, color="ink", width=0.6, fill="white" if hollow else "accent")
    if label:
        c.label((x, y + (0.12 if pos == "above" else -0.12)), label, pos=pos, size=size, gap=1.5)


def child(c, x, y, name="", s=1.6, label=True, size="large"):
    """Lan, Ben or Kim standing on (x, y): a round head and a body, as in S2. Lan has two buns of hair, Ben a cap
    and Kim a bow, so the three differ in shape and not only in tint."""
    fills = {"Lan": tint("accent", 0.7), "Ben": tint("accent", 0.4), "Kim": tint("accent", 0.85)}
    fill = fills.get(name, tint("accent", 0.7))
    hx, hy, r = x, y + 0.92 * s, 0.25 * s
    dark = tint("accent", 0.25)
    if name == "Lan":
        for side in (-1, 1):
            c.circle((hx + side * r * 1.05, hy + r * 0.45), r * 0.38, color="ink", width=THIN, fill=dark)
    body = [(x - 0.3 * s, y), (x - 0.3 * s, y + 0.35 * s)]
    body += [(x + 0.3 * s * math.cos(t), y + 0.35 * s + 0.3 * s * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
    body += [(x + 0.3 * s, y)]
    c.polygon(body, color="ink", width=THIN, fill=fill)
    c.circle((hx, hy), r, color="ink", width=THIN, fill="white")
    for sx in (-1, 1):
        c.circle((hx + sx * 0.08 * s, hy + 0.03 * s), 0.025 * s, color=None, fill="ink")
    c.arc((hx, hy - 0.03 * s), 0.085 * s, 200, 340, color="ink", width=THIN)
    if name == "Ben":
        cap = [(hx + r * 1.02 * math.cos(t), hy + r * 0.25 + r * 1.02 * math.sin(t))
               for t in np.linspace(math.pi, 0, 19)]
        c.polygon(cap, color="ink", width=THIN, fill=dark)
        c.polygon([(hx + r * 0.6, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.38),
                   (hx + r * 0.6, hy + r * 0.38)], color="ink", width=THIN, fill=dark)
    if name == "Kim":
        bx, by = hx + r * 0.55, hy + r * 0.95
        for sx in (-1, 1):
            c.polygon([(bx, by), (bx + sx * 0.2 * s / 1.6, by + 0.11 * s / 1.6),
                       (bx + sx * 0.2 * s / 1.6, by - 0.11 * s / 1.6)], color="ink", width=THIN, fill=dark)
        c.circle((bx, by), 0.045 * s / 1.6, color=None, fill="ink")
    if label and name:
        c.text((x, y - 0.3), name, size=size)


assert tex(4752) == "4752" and tex(25000) == "25\\,000" and tex(3040500) == "3\\,040\\,500"
