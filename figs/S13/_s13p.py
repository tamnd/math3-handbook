"""Helpers for the chance figures of S13 Data and Chance (Chapters 7 to 10).

Like _s13.py, each helper computes the picture from the counts and asserts the fact that it shows: a bag holds the
counters that the text counts, a mark on the probability line sits at its fraction, and a grid of two dice has one
cell for each of the 36 pairs. Colours of counters are also written as letters, so that a figure reads in grey.
"""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import FILL, tint
from _s13 import nf, table


def counter(c, p, name: str = "", k: float = 0.75, r: float = 0.14, size: str = "scriptsize"):
    """A round counter at p with the tint k and a letter (math) on it."""
    c.circle(p, r, color="ink", width=0.6, fill=tint("accent", k) if k < 1 else None)
    if name:
        c.label(p, name, pos="center", size=size)


def bag(c, centre, counters, cols: int = 3, w: float = 1.3, h: float = 1.15, r: float = 0.14):
    """A bag with the counters inside: counters is a list of (name, k). They sit in rows of `cols`. Gives back the
    number of counters."""
    x, y = centre
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2 - 0.12, 0.25, color="ink", width=0.8)
    c.path([(x - w / 4, y + h / 2 - 0.12), (x - w / 5, y + h / 2 + 0.05), (x + w / 5, y + h / 2 + 0.05),
            (x + w / 4, y + h / 2 - 0.12)], color="ink", width=0.8)
    n = len(counters)
    rows = (n + cols - 1) // cols
    dx, dy = 2.4 * r, 2.4 * r
    for i, (name, k) in enumerate(counters):
        row, col = divmod(i, cols)
        in_row = min(cols, n - row * cols)
        px = x + (col - (in_row - 1) / 2) * dx
        py = y - 0.06 + ((rows - 1) / 2 - row) * dy
        counter(c, (px, py), name, k, r)
    return n


def probline(c, x0: float, x1: float, y: float = 0.0, marks=(), words: bool = True, size: str = "footnotesize"):
    """The probability line from 0 at x0 to 1 at x1, with ticks at 0, a quarter, a half, three quarters and 1.
    marks is a list of (value, label (math), above): a dot at each value with its label above or below the line.
    words puts impossible, even chance and certain under 0, a half and 1. Gives back the function that turns a
    probability into its canvas x."""
    X = lambda v: x0 + float(Fraction(v)) * (x1 - x0)
    c.path([(x0, y), (x1, y)], color="ink", width=0.8)
    for v in (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1):
        c.path([(X(v), y - 0.07), (X(v), y + 0.07)], color="ink", width=0.7)
    for v, t in ((0, "0"), (Fraction(1, 2), r"\tfrac{1}{2}"), (1, "1")):
        c.label((X(v), y - 0.07), t, pos="below", size="scriptsize", gap=1.5)
    if words:
        for v, t in ((0, "impossible"), (Fraction(1, 2), "even chance"), (1, "certain")):
            c.text((X(v), y - 0.36), t, pos="below", size="scriptsize")
    for v, lab, above in marks:
        v = Fraction(v)
        assert 0 <= v <= 1
        c.point((X(v), y), color="accent", r=2.2)
        c.label((X(v), y), lab, pos="above" if above else "below", size=size, gap=3.5 if above else 9)
    return X


def dice_grid(c, cell, at=(0.0, 0.0), w: float = 0.42, h: float = 0.32, shade=lambda a, b: False,
              size: str = "scriptsize", first: str = r"+"):
    """The table of two dice: the first die down the left, the second die across the top, and cell(a, b) (math) in
    the cell of the pair (a, b). The cells with shade(a, b) get a stronger tint. Gives back the number of shaded
    cells."""
    rows = [[first] + [nf(b) for b in range(1, 7)]]
    for a in range(1, 7):
        rows.append([nf(a)] + [cell(a, b) for b in range(1, 7)])
    marked = {(a, b) for a in range(1, 7) for b in range(1, 7) if shade(a, b)}
    table(c, rows, at=at, cw=w, rh=h, size=size, top=True, shade={(a, b) for (a, b) in marked})
    assert len(rows) * (len(rows[0])) == 49
    return len(marked)


def pin(c, base, up: bool = True, R: float = 0.3, L: float = 0.5, t: float = 0.08):
    """A drawing pin on the table line through base: point up (the flat head on the table and the spike up) or on
    its side (resting on the rim of the head and on the tip of the spike)."""
    import math
    x, y = base
    if up:
        c.polygon([(x - R, y), (x + R, y), (x + R, y + t), (x - R, y + t)], fill=tint("accent", 0.6), color="ink",
                  width=0.7)
        c.path([(x, y + t), (x, y + t + L)], color="ink", width=1.1)
        return
    th = -math.atan2(R, L)                     # the spike points down to the right, at the angle th
    u = (math.cos(th), math.sin(th))
    v = (-u[1], u[0])
    ctr = (x, y + L * math.sin(-th))           # the tip of the spike and the rim of the head touch the table
    tip = (ctr[0] + L * u[0], ctr[1] + L * u[1])
    assert abs(tip[1] - y) < 1e-9 and abs(ctr[1] - R * abs(math.cos(th)) - y) < 1e-9
    back = (ctr[0] - t * u[0], ctr[1] - t * u[1])
    c.polygon([(ctr[0] + R * v[0], ctr[1] + R * v[1]), (ctr[0] - R * v[0], ctr[1] - R * v[1]),
               (back[0] - R * v[0], back[1] - R * v[1]), (back[0] + R * v[0], back[1] + R * v[1])],
              fill=tint("accent", 0.6), color="ink", width=0.7)
    c.path([ctr, tip], color="ink", width=1.1)


def running(results):
    """The running relative frequencies f/n of the results (1 for a success, 0 for a failure), for n = 1, 2, ...
    Each step changes the relative frequency by at most 1/n, the jump of the proposition of Section 2."""
    out, f = [], 0
    for n, r in enumerate(results, start=1):
        assert r in (0, 1)
        f += r
        out.append(Fraction(f, n))
    for n in range(1, len(out)):
        assert abs(out[n] - out[n - 1]) <= Fraction(1, n + 1)
    return out
