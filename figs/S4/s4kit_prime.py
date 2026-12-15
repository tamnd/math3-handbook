"""Helpers for the figures of S4 Chapter 9 (prime numbers). It has no @figure, so it draws nothing by itself, and its
name does not start with _, so a change here draws again only the figures of Chapter 9.

    factors    the factors of a whole number, from 1 up
    is_prime   True when a number has exactly two factors
    primes     the primes up to a bound, found with the sieve of Eratosthenes and checked against is_prime
    shapes     the rectangles of n tiles, as pairs (rows, columns) with rows <= columns
    tiles      a rectangle of square tiles, rows by columns, with an outline in ink
    cross      a slash over a square, the mark of a number that is crossed out
    box        a number in a box, for the pictures that break a number up; an empty text gives an empty box

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the captions
say the rest.
"""

from __future__ import annotations

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)


def factors(n: int) -> list[int]:
    assert n >= 1
    return [d for d in range(1, n + 1) if n % d == 0]


def is_prime(n: int) -> bool:
    return len(factors(n)) == 2


def primes(top: int) -> list[int]:
    """The sieve: cross out 1, then the multiples of each number that is left, from its square on."""
    left = set(range(2, top + 1))
    k = 2
    while k * k <= top:
        if k in left:
            left -= set(range(k * k, top + 1, k))
        k += 1
    out = sorted(left)
    assert out == [n for n in range(1, top + 1) if is_prime(n)]
    return out


def shapes(n: int) -> list[tuple[int, int]]:
    """The rectangles of n tiles, each one once: rows <= columns."""
    return [(r, n // r) for r in factors(n) if r <= n // r]


def tiles(c, rows: int, cols: int, at=(0.0, 0.0), u: float = 0.4, fill=FILL, width: float = LINE):
    """rows x cols square tiles of side u; at is the top left corner. Gives back (x0, y0, x1, y1)."""
    x0, y0 = at
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * u, y0 - (i + 1) * u
            c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], color="ink", width=THIN, fill=fill)
    c.polygon([(x0, y0 - rows * u), (x0 + cols * u, y0 - rows * u), (x0 + cols * u, y0), (x0, y0)],
              color="ink", width=width)
    return x0, y0 - rows * u, x0 + cols * u, y0


def cross(c, p, s: float, color="muted", width: float = 0.45):
    """One slash over a square of side s: the number under it stays easy to read."""
    x, y = p
    h = s * 0.38
    c.segment((x - h, y - h), (x + h, y + h), color=color, width=width)


def box(c, p, text: str, w: float = 0.9, h: float = 0.6, fill="white"):
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=LINE, fill=fill)
    if text:
        c.label((x, y), text, pos="center")
