"""Helpers for the figures of S10 Integers and Rational Numbers.

Each helper draws on a Canvas of mhb.figlib, in the units of the canvas (one unit is about a centimetre at print
size), and computes every position from the numbers of the mathematics. A helper asserts the fact that its picture
shows: a move on the number line ends at the sum, a factor tree multiplies back to its number, a point of the plane
sits at its coordinates. So a picture can never disagree with the text that uses it.

Shapes carry the meaning, so that a figure reads in grey: a positive counter is a filled disc with a plus, a
negative counter is a white disc with a thick ring and a minus, the negative half of a number line has a light tint
under it, and a move to the left is a dashed arc.
"""

from __future__ import annotations

import math
from fractions import Fraction

from mhb.figlib import tint

NEG = 0.9            # the tint under the negative half of a number line
LINE = 0.8           # outlines, in points


# ---------------------------------------------------------------------------------------------------- numbers
def nf(v, frac: str = "tfrac") -> str:
    """A number as the text prints it in math: -3, 2.5, -0.75; a Fraction that is not a short decimal as
    -\\tfrac{a}{b}. Numbers of 10,000 and more get the thin comma 10{,}000."""
    if isinstance(v, str):
        return v
    q = Fraction(v).limit_denominator(10000) if isinstance(v, float) else Fraction(v)
    sign = "-" if q < 0 else ""
    q = abs(q)
    if q.denominator == 1:
        n = q.numerator
        return sign + (f"{n:,}".replace(",", "{,}") if n >= 10000 else str(n))
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1 and frac != "always":
        return sign + f"{float(q):.6f}".rstrip("0").rstrip(".")
    return f"{sign}\\{frac if frac != 'always' else 'tfrac'}{{{q.numerator}}}{{{q.denominator}}}"


# ---------------------------------------------------------------------------------------------------- number line
def signed_line(c, a, b, unit: float = 0.6, y: float = 0.0, step=1, every: int = 1, labels=None,
                shade: bool = True, size: str = "footnotesize", over: float = 0.35, ticks: bool = True,
                arrows: str = "<->", color: str = "ink"):
    """A number line from a to b (a < 0 <= b or any a < b) at height y, with the number v at x = v * unit. A tick
    at each step and the number at every `every`-th tick; labels maps a number to its own label ("" for none). With
    shade=True a light band lies under the negative part, so that the two sides of 0 read apart in grey. Gives
    back the function that turns a number into its x."""
    a, b, step = Fraction(a), Fraction(b), Fraction(step)
    X = lambda v: float(v) * unit
    if shade and a < 0:
        top = min(Fraction(0), b)
        c.polygon([(X(a) - over, y - 0.09), (X(top), y - 0.09), (X(top), y + 0.09), (X(a) - over, y + 0.09)],
                  fill=tint("accent", NEG), color=tint("accent", NEG), width=0.1)
    c.path([(X(a) - over, y), (X(b) + over, y)], color=color, width=0.7, arrow=arrows)
    if ticks:
        k, v = 0, a
        while v <= b:
            c.tick((X(v), y), (0, 1), length=4.5 if v == 0 else 3.5, width=0.9 if v == 0 else 0.6)
            if k % every == 0:
                lab = labels.get(v, nf(v)) if isinstance(labels, dict) else nf(v)
                if lab:
                    c.label((X(v), y), lab, pos="below", size=size, gap=3.2)
            k, v = k + 1, v + step
    return X


def move(c, X, start, change, y: float = 0.0, label: str | None = None, rise: float = 0.55, below: bool = False,
         color: str = "accent", width: float = 1.0):
    """The move from `start` by `change` along a number line with the scale X: an arc with an arrow tip from the
    point of start to the point of start + change. A move to the left (change < 0) is dashed. The label (by
    default the change with its sign, as +5 or -3) sits over the top of the arc. Gives back the end number."""
    end = Fraction(start) + Fraction(change)
    xa, xb = X(start), X(end)
    s = -1 if below else 1
    h = rise * min(1.0, 0.45 + abs(xb - xa) * 0.12)
    pts = [(xa + (xb - xa) * t, y + s * (0.08 + 4 * h * t * (1 - t))) for t in [k / 40 for k in range(41)]]
    c.path(pts, color=color, width=width, arrow="->", dash="dashed" if change < 0 else "solid")
    if label is None:
        label = ("+" if change > 0 else "") + nf(change)
    if label:
        c.label(((xa + xb) / 2, y + s * (0.08 + h)), label, pos="below" if below else "above", color=color,
                gap=1.4, size="small")
    return end


def dot(c, X, v, y: float = 0.0, label: str | None = None, pos: str = "above", hollow: bool = False,
        color: str = "accent", r: float = 2.4, size: str = "small"):
    """A dot on the number line at the number v, with an optional label (math)."""
    c.point((X(v), y), color=color, r=r, hollow=hollow)
    if label:
        c.label((X(v), y), label, pos=pos, size=size, gap=r + 2.0, color="ink")


def mirror(c, X, v, y: float = 0.0, rise: float = 0.55, color: str = "muted", label: bool = False):
    """The pair v and -v as a dashed arch over 0: the two numbers are at the same distance from 0, on the two
    sides."""
    assert v != 0
    xa, xb = X(-abs(v)), X(abs(v))
    h = rise * min(1.0, 0.35 + (xb - xa) * 0.08)
    pts = [(xa + (xb - xa) * t, y + 0.1 + 4 * h * t * (1 - t)) for t in [k / 48 for k in range(49)]]
    c.path(pts, color=color, width=0.6, dash="dashed")
    for w in (-abs(v), abs(v)):
        c.point((X(w), y), color="accent", r=2.2)
    if label:
        c.label((X(0), y + 0.1 + h), f"{nf(abs(v))} \\text{{ and }} {nf(-abs(v))}", pos="above", size="footnotesize")


def brace_under(c, X, a, b, y: float, text: str, size: str = "small", depth: float = 0.5):
    """A brace under the number line from the number a to the number b, with its label (math) under it."""
    lo, hi = sorted((Fraction(a), Fraction(b)))
    c.brace((X(hi), y - depth), (X(lo), y - depth), text, size=size)


# ---------------------------------------------------------------------------------------------------- counters
def counter(c, p, sign: int, r: float = 0.24):
    """A counter at p: sign +1 is a filled disc with a plus, sign -1 a white disc with a thick ring and a minus."""
    x, y = p
    if sign > 0:
        c.circle((x, y), r, fill=tint("accent", 0.45), color="accent", width=0.8)
        c.path([(x - r * 0.5, y), (x + r * 0.5, y)], color="ink", width=1.1)
        c.path([(x, y - r * 0.5), (x, y + r * 0.5)], color="ink", width=1.1)
    else:
        c.circle((x, y), r, fill="white", color="ink", width=1.4)
        c.path([(x - r * 0.5, y), (x + r * 0.5, y)], color="ink", width=1.1)


def counters(c, signs, at=(0, 0), step: float = 0.62, cols: int = 6, r: float = 0.24):
    """A group of counters in rows of `cols`, the first row on top, one counter for each sign in signs (+1 or
    -1). Gives back the centres."""
    x0, y0 = at
    pts = []
    for i, s in enumerate(signs):
        row, col = divmod(i, cols)
        p = (x0 + col * step, y0 - row * step)
        counter(c, p, s, r)
        pts.append(p)
    return pts


def zero_pairs(c, pos: int, neg: int, at=(0, 0), step: float = 0.62, r: float = 0.24, loop: bool = True):
    """pos positive and neg negative counters in two rows (positive on top), each matched pair in a dashed loop.
    The value of the group is pos - neg: the pairs make 0 and the counters left over give the value. Gives back
    the value."""
    x0, y0 = at
    for i in range(pos):
        counter(c, (x0 + i * step, y0), +1, r)
    for i in range(neg):
        counter(c, (x0 + i * step, y0 - step), -1, r)
    if loop:
        for i in range(min(pos, neg)):
            x = x0 + i * step
            c.rounded_rect(x - r - 0.08, y0 - step - r - 0.08, x + r + 0.08, y0 + r + 0.08, r=r + 0.06,
                           color="muted", width=0.6, dash="dashed")
    return pos - neg


# ---------------------------------------------------------------------------------------------------- thermometer
def thermometer(c, lo: int, hi: int, value, at=(0, 0), unit: float = 0.18, step: int = 5, w: float = 0.32,
                label_side: str = "right", size: str = "footnotesize", mark=None):
    """A thermometer with a scale from lo to hi degrees, the column filled up to `value`, at (x, y) of its 0. The
    scale has a tick at each degree and a number at each `step`. mark: other values to point at with a small
    triangle. Gives back the function that turns a temperature into its y."""
    assert lo <= value <= hi
    x0, y0 = at
    Y = lambda t: y0 + float(t) * unit
    top, bot = Y(hi) + 0.25, Y(lo) - 0.15
    c.rounded_rect(x0 - w / 2, bot, x0 + w / 2, top, r=w / 2, fill="white", color="ink", width=0.8)
    c.circle((x0, bot - 0.22), 0.3, fill=tint("accent", 0.2), color="ink", width=0.8)
    c.polygon([(x0 - w / 4, bot - 0.1), (x0 + w / 4, bot - 0.1), (x0 + w / 4, Y(value)), (x0 - w / 4, Y(value))],
              fill=tint("accent", 0.2), color=tint("accent", 0.2), width=0.1)
    sx = 1 if label_side == "right" else -1
    for t in range(lo, hi + 1):
        big = t % step == 0
        x1 = x0 + sx * (w / 2)
        c.path([(x1, Y(t)), (x1 + sx * (0.16 if big else 0.08), Y(t))], color="ink", width=0.7 if t == 0 else 0.4)
        if big:
            c.label((x1 + sx * 0.18, Y(t)), nf(t), pos="right" if sx > 0 else "left", size=size, gap=1.5)
    c.text((x0, top + 0.05), "°C", pos="above", size=size)
    for m in (mark or ()):
        xm = x0 - sx * (w / 2 + 0.05)
        c.polygon([(xm, Y(m)), (xm - sx * 0.2, Y(m) + 0.1), (xm - sx * 0.2, Y(m) - 0.1)], fill="ink", color="ink",
                  width=0.3)
    return Y


# ---------------------------------------------------------------------------------------------------- plane
def plane(c, x0: int, x1: int, y0: int, y1: int, unit: float = 0.5, every: int = 1, names=("x", "y"),
          grid: bool = True, size: str = "scriptsize", numbers: bool = True):
    """The coordinate plane from x0 to x1 and y0 to y1 (whole numbers, x0 < 0 < x1 and y0 < 0 < y1), one unit
    for each whole number, with a light grid, the two axes with arrows, and numbers at every `every`-th line.
    Gives back the function that turns a point (x, y) into its place on the canvas."""
    P = lambda p: (float(p[0]) * unit, float(p[1]) * unit)
    if grid:
        for k in range(x0, x1 + 1):
            c.path([P((k, y0)), P((k, y1))], color="light", width=0.4)
        for k in range(y0, y1 + 1):
            c.path([P((x0, k)), P((x1, k))], color="light", width=0.4)
    c.path([P((x0 - 0.5, 0)), P((x1 + 0.6, 0))], color="ink", width=0.7, arrow="->")
    c.path([P((0, y0 - 0.5)), P((0, y1 + 0.6))], color="ink", width=0.7, arrow="->")
    c.label(P((x1 + 0.6, 0)), names[0], pos="below", size="small", gap=2)
    c.label(P((0, y1 + 0.6)), names[1], pos="left", size="small", gap=2)
    if numbers:
        for k in range(x0, x1 + 1):
            if k != 0 and k % every == 0:
                c.label(P((k, 0)), nf(k), pos="below", size=size, gap=2)
        for k in range(y0, y1 + 1):
            if k != 0 and k % every == 0:
                c.label(P((0, k)), nf(k), pos="left", size=size, gap=2)
        c.label(P((0, 0)), "0", pos="below left", size=size, gap=1.5)
    return P


# ---------------------------------------------------------------------------------------------------- factor trees
def factor_tree(c, n: int, splits: dict, at=(0, 0), dx: float = 1.3, dy: float = 0.9, shrink: float = 0.62,
                size: str = "normalsize"):
    """A factor tree of n: splits maps a number to its pair of factors (a, b) with a * b equal to the number; a
    number with no split is a leaf, and a leaf must be a prime. Each leaf is in a circle. The branches spread by
    dx, which shrinks by `shrink` at each level. Gives back the list of the leaves from left to right."""
    leaves = []

    def is_prime(m):
        return m > 1 and all(m % d for d in range(2, int(math.isqrt(m)) + 1))

    def grow(m, p, w):
        if m in splits:
            a, b = splits[m]
            assert a * b == m, f"{a} x {b} is not {m}"
            c.label(p, nf(m), pos="center", size=size)
            for k, f in ((-1, a), (1, b)):
                q = (p[0] + k * w, p[1] - dy)
                c.path([(p[0] + k * 0.12, p[1] - 0.22), (q[0] - k * 0.1, q[1] + 0.25)], color="ink", width=0.6)
                grow(f, q, w * shrink)
        else:
            assert is_prime(m), f"the leaf {m} is not a prime"
            c.circle(p, 0.27, fill=tint("accent", 0.75), color="accent", width=0.8)
            c.label(p, nf(m), pos="center", size=size)
            leaves.append(m)

    grow(n, at, dx)
    assert math.prod(leaves) == n
    return leaves
