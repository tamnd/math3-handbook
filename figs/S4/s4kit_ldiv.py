"""Helpers for the figures of S4, Chapter 6 (long division). It has no @figure, so it draws nothing by itself, and its
name does not start with _, so a change here draws again only the figures that import it.

    long_steps, long_division   the steps of a long division, and the written work: the divisor on the left of a
                                bracket, the dividend under the bar, the quotient over it, each product and each
                                rest in the columns of its digits (the layout of S6, Chapter 6, for whole numbers)
    flat, rod, cube, blocks     base ten blocks seen from the front: a hundred, a ten and a one
    tray                        a tray that holds the share of one group
    card                        a digit card for the game
    child                       Lan, Ben and Kim, as in S2 and S3
    check                       stop the drawing when a number of the picture is not the number of the text

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. The zeros that hold a place
in a quotient are in the accent. Labels are short; the captions say the rest.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.7)
DARK = tint("accent", 0.4)


def check(name: str, got, want):
    """Stop the drawing when a number in the picture is not the number of the text."""
    if got != want:
        raise ValueError(f"{name}: the picture has {got}, the text says {want}")


def long_steps(dividend: int, divisor: int):
    """The long division of the whole number `dividend` by `divisor`, digit by digit.

    Gives back (digits, quotient, rows, rest): the digits of the dividend, the quotient digit over each column (None
    before the first digit), the rows under the dividend as (text, last column, underline), and the remainder."""
    assert dividend >= 0 and divisor > 0
    digits = [int(ch) for ch in str(dividend)]
    n = len(digits)
    quotient = [None] * n
    rows = []
    cur, started, pending = 0, False, False
    for j, d in enumerate(digits):
        cur = cur * 10 + d
        q = cur // divisor
        if q > 0 or started or j == n - 1:
            quotient[j] = q
        if q > 0:
            started = True
            if pending:
                rows.append((str(cur), j, False))
            rows.append((str(q * divisor), j, True))
            cur -= q * divisor
            pending = True
    rows.append((str(cur), n - 1, False))
    q = int("".join(str(v) for v in quotient if v is not None))
    assert q == dividend // divisor and cur == dividend % divisor
    return digits, quotient, rows, cur


def long_division(c, dividend: int, divisor: int, at=(0.0, 0.0), cw=0.42, rh=0.5, size="large", mark=(),
                  mark_color="accent", zero_color="accent", rest=True, upto=None, wrong=None):
    """Draw the long division of `dividend` by `divisor`; the top left of the dividend row is at `at`.

    Rows whose index is in `mark` are in `mark_color`, and a 0 inside the quotient is in `zero_color`. With rest, the
    remainder is written as "r 1" after the quotient when it is not 0. `upto` draws only the first rows (and the
    quotient digits that they use). `wrong` = (quotient digits over each column, None for none; rows) draws written
    work given by hand instead, such as the work of a child with an error.
    Gives back a dict: the quotient, the remainder, the x of each column, and the lowest y."""
    digits, quotient, rows, r = long_steps(dividend, divisor)
    if wrong is not None:
        quotient, rows = wrong
        assert len(quotient) == len(digits)
    x0, y0 = at
    n = len(digits)

    def X(j):
        return x0 + j * cw + cw / 2

    xr = X(n - 1) + cw / 2 + 0.1
    xl = x0 - 0.05
    for j, d in enumerate(digits):
        c.label((X(j), y0 - rh / 2), str(d), pos="center", size=size)
    c.segment((xl, y0), (xr, y0), color="ink", width=0.9)
    c.path([(xl, y0), (xl + 0.06, y0 - rh * 0.5), (xl, y0 - rh)], color="ink", width=0.9)
    c.label((xl - 0.08, y0 - rh / 2), str(divisor), pos="left", size=size, gap=1.0)
    shown = rows if upto is None else rows[:upto]
    last_col = max((last for _, last, _ in shown), default=-1) if upto is not None else n - 1
    started = False
    for j, q in enumerate(quotient):
        if q is None or j > last_col:
            continue
        col = zero_color if (q == 0 and started) else "ink"
        started = True
        c.label((X(j), y0 + rh / 2), str(q), pos="center", size=size, color=col)
    if rest and r and upto is None and wrong is None:
        c.label((X(n - 1) + cw / 2 + 0.05, y0 + rh / 2), f"\\text{{ r }}{r}", pos="right", size=size, gap=0.5)
    y = y0
    for i, (text, last, under) in enumerate(shown):
        y = y0 - rh * (i + 1.5)
        col = mark_color if i in mark else "ink"
        for k, ch in enumerate(reversed(text)):
            c.label((X(last - k), y), ch, pos="center", size=size, color=col)
        if under:
            first = last - len(text) + 1
            c.segment((X(first) - cw / 2 - 0.05, y - rh / 2 + 0.04), (X(last) + cw / 2 + 0.05, y - rh / 2 + 0.04),
                      color="ink", width=0.6)
    q = "".join("" if v is None else str(v) for v in quotient)
    return {"q": q, "r": r, "x": [X(j) for j in range(n)], "y": y - rh / 2, "rows": rows}


def flat(c, x, y, u=0.06, fill=FILL, grid=True):
    """A hundred: a square of 10 by 10 small squares, lower left corner at (x, y)."""
    c.polygon([(x, y), (x + 10 * u, y), (x + 10 * u, y + 10 * u), (x, y + 10 * u)], color="ink", width=LINE, fill=fill)
    if grid:
        for k in range(1, 10):
            c.segment((x + k * u, y), (x + k * u, y + 10 * u), color="ink", width=THIN * 0.5)
            c.segment((x, y + k * u), (x + 10 * u, y + k * u), color="ink", width=THIN * 0.5)
    return 10 * u


def rod(c, x, y, u=0.06, fill=FILL):
    """A ten: a column of 10 small squares."""
    c.polygon([(x, y), (x + u, y), (x + u, y + 10 * u), (x, y + 10 * u)], color="ink", width=LINE * 0.8, fill=fill)
    for k in range(1, 10):
        c.segment((x, y + k * u), (x + u, y + k * u), color="ink", width=THIN * 0.5)
    return u


def cube(c, x, y, u=0.06, fill=FILL):
    """A one: a small square."""
    c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], color="ink", width=LINE * 0.7, fill=fill)
    return u


def blocks(c, x, y, h=0, t=0, o=0, u=0.06, gap=None, fills=(FILL, FILL, FILL), ones_per_col=5):
    """h hundreds, t tens and o ones in a row from (x, y), the ones in columns of `ones_per_col`. Gives back the x
    after the last block."""
    g = 0.5 * u if gap is None else gap
    for _ in range(h):
        x += flat(c, x, y, u, fills[0]) + 2 * g
    for _ in range(t):
        x += rod(c, x, y, u, fills[1]) + g
    if t:
        x += g
    for k in range(o):
        cx = x + (k // ones_per_col) * (u + g)
        cy = y + (k % ones_per_col) * (u + g)
        cube(c, cx, cy, u, fills[2])
    if o:
        x += ((o - 1) // ones_per_col + 1) * (u + g)
    return x


def tray(c, x, y, w, h, fill="white"):
    """A tray with its lower left corner at (x, y): the place of one share."""
    c.rounded_rect(x, y, x + w, y + h, min(0.08, h / 4), color="ink", width=THIN, fill=fill)


def card(c, x: float, y: float, text: str, w: float = 0.8, h: float = 1.1, fill: str = "white", size: str = "LARGE"):
    """A digit card with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + w, y + h, 0.1, color="ink", width=LINE, fill=fill)
    c.label((x + w / 2, y + h / 2), text, pos="center", size=size)


def child(c, x: float, y: float, name: str = "", s: float = 1.6, label: bool = True, size: str = "large"):
    """Lan, Ben or Kim standing on (x, y): a round head and a body, as in S2 and S3. Lan has two buns of hair, Ben a
    cap and Kim a bow, so the three differ in shape and not only in tint."""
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
        cap = [(hx + r * 1.02 * math.cos(t), hy + r * 0.25 + r * 1.02 * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
        c.polygon(cap, color="ink", width=THIN, fill=dark)
        c.polygon([(hx + r * 0.6, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.38),
                   (hx + r * 0.6, hy + r * 0.38)], color="ink", width=THIN, fill=dark)
    if name == "Kim":
        bx, by = hx + r * 0.55, hy + r * 0.95
        for sx in (-1, 1):
            c.polygon([(bx, by), (bx + sx * 0.2 * s / 1.6, by + 0.11 * s / 1.6), (bx + sx * 0.2 * s / 1.6,
                       by - 0.11 * s / 1.6)], color="ink", width=THIN, fill=dark)
        c.circle((bx, by), 0.045 * s / 1.6, color=None, fill="ink")
    if label and name:
        c.text((x, y - 0.3), name, size=size)
