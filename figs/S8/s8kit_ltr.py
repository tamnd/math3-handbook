"""The kit of S8, Chapter 3 (A letter for a number). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size). The helpers that
draw things to count give back how many they drew, so that a figure can check the count against its rule.

    matchstick, stick_squares, stick_triangles   lolly sticks; a row of squares; a row of triangles
    cup                                          a cup (seen from the side) with a letter or with counters
    table_legs                                   a small table with its four legs
    garden                                       a row of flower beds with a border of paving stones
    card                                         a rounded card with a number or a letter on it
    check                                        stops the build when a computed number is not the expected one
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import tint
from mhb.figlib.school import counter

THIN = 0.5
STICK = tint("accent", 0.8)
DARK = tint("accent", 0.3)
LIGHT = tint("accent", 0.85)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def matchstick(c, p, q, w: float = 0.1):
    """A lolly stick from p to q with round ends, drawn a little shorter than pq so that the ends do not touch."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    length = float(np.linalg.norm(q - p))
    k = min(1.0, length / 0.8)
    d = (q - p) / length
    n = np.array([-d[1], d[0]]) * w * k / 2
    a, b = p + 0.1 * length * d, q - 0.1 * length * d
    c.polygon([a + n, b + n, b - n, a - n], color="ink", width=0.35, fill=STICK)


def stick_squares(c, n: int, at=(0, 0), s: float = 0.6) -> int:
    """A row of n squares of sticks, lower left corner at `at`. Gives back 3 n + 1."""
    x0, y0 = at
    count = 0
    for i in range(n + 1):
        matchstick(c, (x0 + i * s, y0), (x0 + i * s, y0 + s))
        count += 1
    for i in range(n):
        for y in (y0, y0 + s):
            matchstick(c, (x0 + i * s, y), (x0 + (i + 1) * s, y))
            count += 1
    return count


def stick_triangles(c, n: int, at=(0, 0), s: float = 0.6) -> int:
    """A row of n triangles of sticks, pointing up and down in turn; each new triangle shares a side with the one
    before it. Gives back 2 n + 1."""
    x0, y0 = at
    h = s * np.sqrt(3) / 2
    # the corners along the bottom (b) and the top (t) of the strip
    bottom = [(x0 + k * s, y0) for k in range(n + 2)]
    top = [(x0 + s / 2 + k * s, y0 + h) for k in range(n + 2)]
    count = 0
    matchstick(c, bottom[0], top[0])
    count += 1
    for i in range(n):
        k = i // 2
        if i % 2 == 0:  # an upward triangle: the bottom side and the right side
            matchstick(c, bottom[k], bottom[k + 1])
            matchstick(c, bottom[k + 1], top[k])
        else:  # a downward triangle: the top side and the right side
            matchstick(c, top[k], top[k + 1])
            matchstick(c, top[k + 1], bottom[k + 1])
        count += 2
    return count


def cup(c, x: float, y: float, w: float = 0.9, h: float = 0.8, letter: str = "", counters: int = 0):
    """A cup seen from the side, standing on (x, y) with its middle at x. With `letter`, the letter is written on
    the cup; with `counters`, that many counters lie in front of it, in a column of two."""
    c.polygon([(x - w / 2, y + h), (x + w / 2, y + h), (x + 0.36 * w, y), (x - 0.36 * w, y)], color="ink",
              width=0.8, fill=LIGHT)
    c.segment((x - w / 2 - 0.04, y + h), (x + w / 2 + 0.04, y + h), color="ink", width=1.0)
    if letter:
        c.label((x, y + h / 2), letter, pos="center", size="large")
    r = 0.11
    for i in range(counters):
        col, row = i % 2, i // 2
        counter(c, (x - 0.13 + 0.26 * col, y + h - 0.16 - 0.25 * row), r=r)


def table_legs(c, x: float, y: float, w: float = 0.9) -> int:
    """A small table seen a little from above: a top and four legs. (x, y) is the foot of the front left leg.
    Gives back 4."""
    d = 0.22
    top = y + 0.55
    c.polygon([(x - 0.08, top), (x + w + 0.08, top), (x + w + d + 0.08, top + d), (x + d - 0.08, top + d)],
              color="ink", width=0.7, fill=LIGHT)
    for lx, ly in ((x + d, y + d), (x + w + d, y + d)):  # the back legs, partly hidden
        c.segment((lx, ly + 0.05), (lx, top), color="ink", width=1.4)
    for lx in (x, x + w):
        c.segment((lx, y), (lx, top), color="ink", width=1.6)
    return 4


def garden(c, n: int, at=(0, 0), s: float = 0.3) -> int:
    """A row of n flower beds (dark squares) with a border of paving stones (light squares) all round. `at` is the
    lower left corner of the border. Gives back the number of paving stones, 2 n + 6."""
    count = 0
    for i in range(n + 2):
        for j in range(3):
            x, y = at[0] + i * s, at[1] + j * s
            bed = j == 1 and 0 < i < n + 1
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=THIN,
                      fill=DARK if bed else LIGHT)
            if not bed:
                count += 1
    return count


def card(c, p, text: str, w: float = 0.8, h: float = 0.7, fill="white", size: str = "large", dash=None):
    """A rounded card centred at p with `text` (math) on it."""
    kw = {"dash": dash} if dash else {}
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08, color="ink", width=0.8,
                   fill=fill, **kw)
    c.label(p, text, pos="center", size=size)
