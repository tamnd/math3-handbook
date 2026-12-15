"""Helpers for the figures of S12, Chapter 8 (is the square root of 2 a fraction?). It has no @figure, so it draws
nothing by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    LIGHT, MID, DARK        three tints of the accent: a start, a part that the text names, a result
    square                  a square with its lower left corner at (x, y), with a light fill and a thin outline
    best_p                  the whole number p for which p/q is closest to sqrt(2), in whole-number arithmetic
    factors                 the prime factors of a whole number n > 1, smallest first, with repeats
    is_square               True when a whole number is the square of a whole number
    ruler                   a straight line with ticks at chosen points and a label under (or over) each tick
    box                     a box with round corners and words or math in its centre

Look: shapes in a light tint with a thin outline, the part that the text names in the accent, helpers muted.
"""

from __future__ import annotations

from math import isqrt

from mhb.figlib import tint

LINE = 0.8
LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.6)
DARK = tint("accent", 0.35)


def square(c, x, y, s, fill=LIGHT, color="ink", width=LINE):
    """A square of side s with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color=color, width=width)


def best_p(q: int) -> int:
    """The whole number p that makes |p/q - sqrt(2)| smallest. With r = isqrt(2 q^2), the answer is r or r + 1:
    r/q < sqrt(2) < (r + 1)/q, and (r + 1)/q is closer exactly when (2r + 1)^2 < 8 q^2."""
    r = isqrt(2 * q * q)
    return r + 1 if (2 * r + 1) ** 2 < 8 * q * q else r


def factors(n: int) -> list[int]:
    """The prime factors of n > 1 with repeats, smallest first, by trial division."""
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def is_square(n: int) -> bool:
    return n >= 0 and isqrt(n) ** 2 == n


def ruler(c, x0, x1, y, marks, labels, size="footnotesize", above=False):
    """A line from x0 to x1 at height y, with a tick at each x of `marks` and the matching label under it (or over
    it, with above=True)."""
    c.segment((x0, y), (x1, y), color="ink", width=0.6)
    for x, t in zip(marks, labels):
        c.tick((x, y), (0, 1), length=5.0, color="ink", width=0.6)
        if t:
            c.label((x, y), t, pos="above" if above else "below", size=size, gap=4)


def box(c, x, y, w, h, text, fill=LIGHT, math=True, size="footnotesize"):
    """A box with round corners, its centre at (x, y), width w and height h, with the text in its centre."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color="ink", width=0.6, fill=fill)
    c.label((x, y), text, pos="center", math=math, size=size)
