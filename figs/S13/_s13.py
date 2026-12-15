"""Helpers for the figures of S13 Data and Chance.

Each helper draws on a Canvas of mhb.figlib and computes every position from the data or the counts. A helper
asserts the fact that its picture shows: a dot plot has one dot for each value, the bars of a histogram add up to
the number of values, a box plot sits at the five numbers of its data, and a tree has one leaf for each outcome.
So a picture can never disagree with the text that uses it.

The statistics follow the book. The median of an even number of values is the mean of the two middle values. The
lower quartile is the median of the values below the median, and the upper quartile is the median of the values
above it; when the number of values is odd, the median itself belongs to neither half.

Shapes carry the meaning, so that a figure reads in grey: data are dots or bars with a light tint, a centre is a
solid accent mark, and a second group is drawn with a lighter tint.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from mhb.figlib import FILL, tint


# ---------------------------------------------------------------------------------------------------- numbers
def nf(v) -> str:
    """A number as the text prints it in math: -3, 2.5, \\tfrac{1}{3}. Numbers of 10,000 and more get 10{,}000."""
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
    if d == 1:
        return sign + f"{float(q):.6f}".rstrip("0").rstrip(".")
    return f"{sign}\\tfrac{{{q.numerator}}}{{{q.denominator}}}"


# ---------------------------------------------------------------------------------------------------- statistics
def mean(xs) -> Fraction:
    xs = list(xs)
    return Fraction(sum(Fraction(x) for x in xs), len(xs))


def median(xs) -> Fraction:
    s = sorted(Fraction(x) for x in xs)
    n = len(s)
    assert n > 0
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def halves(xs):
    """The values below the median and the values above it, as the book takes them for the quartiles."""
    s = sorted(Fraction(x) for x in xs)
    n = len(s)
    return s[: n // 2], s[(n + 1) // 2:]


def five(xs):
    """The five-number summary: the least value, the lower quartile, the median, the upper quartile and the
    greatest value."""
    s = sorted(Fraction(x) for x in xs)
    lo, hi = halves(s)
    return s[0], median(lo), median(s), median(hi), s[-1]


def modes(xs):
    """The values that occur most often."""
    c = Counter(xs)
    top = max(c.values())
    return sorted(v for v, k in c.items() if k == top)


# ---------------------------------------------------------------------------------------------------- axes
def axis(c, x0, x1, ux: float = 0.3, step=1, every: int = 1, at=(0.0, 0.0), name: str | None = None,
         size: str = "scriptsize", numbers: bool = True, over: float = 0.25):
    """A horizontal scale from x0 to x1 at the point `at`, with a tick at each step and a number at every
    `every`-th tick. ux is the canvas length of one unit. name (words) sits below the middle of the scale. Gives
    back the function that turns a value into its canvas x."""
    X = lambda v: at[0] + (float(v) - float(x0)) * ux
    y = at[1]
    c.path([(X(x0) - over, y), (X(x1) + over, y)], color="ink", width=0.7)
    st = Fraction(step)
    k = 0
    v = Fraction(x0)
    while v <= Fraction(x1):
        c.path([(X(v), y), (X(v), y - 0.08 if k % every == 0 else y - 0.05)], color="ink", width=0.6)
        if numbers and k % every == 0:
            c.label((X(v), y - 0.08), nf(v), pos="below", size=size, gap=1.5)
        v += st
        k += 1
    if name:
        c.text(((X(x0) + X(x1)) / 2, y - 0.36), name, pos="below", size="footnotesize")
    return X


def plane(c, x0, x1, y0, y1, ux: float = 0.5, uy: float | None = None, xstep=1, ystep=1, xevery=1, yevery=1,
          names=("x", "y"), grid: bool = True, size: str = "scriptsize", numbers: bool = True, at=(0.0, 0.0)):
    """A frame of two axes for x from x0 to x1 and y from y0 to y1, with a light grid at each step and a number at
    every xevery-th and yevery-th grid line. names are the words at the ends of the axes (math when one letter).
    Gives back the function that turns a point (x, y) into its place on the canvas."""
    uy = ux if uy is None else uy
    P = lambda p: (at[0] + (float(p[0]) - float(x0)) * ux, at[1] + (float(p[1]) - float(y0)) * uy)
    xs, ys = Fraction(xstep), Fraction(ystep)
    gx = [x0 + k * xs for k in range(int((Fraction(x1) - x0) / xs) + 1)]
    gy = [y0 + k * ys for k in range(int((Fraction(y1) - y0) / ys) + 1)]
    if grid:
        for k in gx:
            c.path([P((k, y0)), P((k, y1))], color="light", width=0.4)
        for k in gy:
            c.path([P((x0, k)), P((x1, k))], color="light", width=0.4)
    ex, ey = 0.45 / ux, 0.45 / uy
    c.path([P((x0, y0)), P((x1 + ex, y0))], color="ink", width=0.7, arrow="->")
    c.path([P((x0, y0)), P((x0, y1 + ey))], color="ink", width=0.7, arrow="->")
    for name, p, pos in ((names[0], (x1 + ex, y0), "below"), (names[1], (x0, y1 + ey), "left")):
        if len(name) == 1:
            c.label(P(p), name, pos=pos, size="small", gap=2)
        else:
            c.text(P(p), name, pos="below left" if pos == "below" else "above", size="footnotesize")
    if numbers:
        for k in gx:
            if (k - x0) / xs % xevery == 0:
                c.label(P((k, y0)), nf(k), pos="below", size=size, gap=2)
        for k in gy:
            if k != y0 and (k - y0) / ys % yevery == 0:
                c.label(P((x0, k)), nf(k), pos="left", size=size, gap=2)
    return P


# ---------------------------------------------------------------------------------------------------- data
def dotplot(c, xs, X, y: float = 0.0, gap: float = 0.17, r: float = 2.2, color: str = "accent",
            hollow: bool = False):
    """One dot for each value of xs, stacked in columns above the scale at height y. Gives back the height of
    the tallest column."""
    counts = Counter(Fraction(v) for v in xs)
    assert sum(counts.values()) == len(list(xs))
    for v, k in counts.items():
        for i in range(k):
            c.point((X(v), y + (i + 0.6) * gap), color=color, r=r, hollow=hollow)
    return max(counts.values())


def histogram(c, P, edges, counts, k: float = 0.78, color: str = "accent", labels: bool = False,
              size: str = "scriptsize"):
    """The bars of a histogram in the frame P: the bar from edges[i] to edges[i+1] has the height counts[i].
    labels puts each count above its bar. Gives back the total of the counts."""
    assert len(edges) == len(counts) + 1
    assert all(a < b for a, b in zip(edges, edges[1:]))
    for i, n in enumerate(counts):
        a, b = edges[i], edges[i + 1]
        if n > 0:
            c.polygon([P((a, 0)), P((b, 0)), P((b, n)), P((a, n))], fill=tint(color, k), color="ink", width=0.6)
        if labels:
            c.label(P(((Fraction(a) + Fraction(b)) / 2, n)), nf(n), pos="above", size=size, gap=1.5)
    return sum(counts)


def bin_counts(xs, edges):
    """How many values fall in each interval: a value v belongs to [edges[i], edges[i+1]), and the last interval
    also takes its right end."""
    out = [0] * (len(edges) - 1)
    for v in xs:
        v = Fraction(v)
        for i in range(len(out)):
            if edges[i] <= v < edges[i + 1] or (i == len(out) - 1 and v == edges[-1]):
                out[i] += 1
                break
        else:
            raise AssertionError(f"{v} is outside the intervals")
    return out


def boxplot(c, X, fiv, y: float = 0.0, h: float = 0.4, k: float = 0.8, color: str = "accent", label=None,
            values: bool = False, size: str = "scriptsize", outliers=()):
    """A box plot at height y for the five numbers fiv = (least, lower quartile, median, upper quartile,
    greatest): whiskers from the ends of the box to the least and the greatest value, and a thick line at the
    median. outliers are extra values drawn as hollow dots beyond the whiskers. values puts the five numbers
    below the plot. label (words) goes to the left."""
    lo, q1, md, q3, hi = (Fraction(v) for v in fiv)
    assert lo <= q1 <= md <= q3 <= hi
    c.polygon([(X(q1), y - h / 2), (X(q3), y - h / 2), (X(q3), y + h / 2), (X(q1), y + h / 2)],
              fill=tint(color, k), color="ink", width=0.7)
    c.path([(X(md), y - h / 2), (X(md), y + h / 2)], color=color, width=1.6)
    c.path([(X(lo), y), (X(q1), y)], color="ink", width=0.7)
    c.path([(X(q3), y), (X(hi), y)], color="ink", width=0.7)
    for v in (lo, hi):
        c.path([(X(v), y - h / 4), (X(v), y + h / 4)], color="ink", width=0.7)
    for v in outliers:
        assert Fraction(v) < lo or Fraction(v) > hi
        c.point((X(v), y), color="ink", r=1.8, hollow=True)
    if values:
        for v in (lo, q1, md, q3, hi):
            c.label((X(v), y - h / 2), nf(v), pos="below", size=size, gap=1.5)
    if label:
        c.text((X(lo) - 0.15, y), label, pos="left", size="footnotesize")


# ---------------------------------------------------------------------------------------------------- chance
def tree(c, stages, at=(0.0, 0.0), dx: float = 1.3, dy: float = 0.42, probs=None, leaf=None,
         size: str = "small", color: str = "accent"):
    """A tree diagram that grows to the right from the point `at`. stages is a list of stages, each a list of the
    names (math) of its branches; probs, when given, has the same shape and puts a number on each branch. leaf
    turns the path of names to a leaf into the text (math) at that leaf. The leaves are dy apart. Gives back the
    list of (path, place of the leaf) from top to bottom; its length is the product of the stage sizes."""
    paths = list(product(*[range(len(s)) for s in stages]))
    n = len(paths)
    top = at[1] + (n - 1) * dy / 2
    leaves = {p: (at[0] + len(stages) * dx, top - i * dy) for i, p in enumerate(paths)}

    def place(prefix):
        ys = [leaves[p][1] for p in paths if p[: len(prefix)] == prefix]
        return (at[0] + len(prefix) * dx, sum(ys) / len(ys))

    c.point(place(()), color="ink", r=1.6)
    for depth in range(len(stages)):
        for prefix in sorted({p[:depth] for p in paths}):
            a = place(prefix)
            for j, name in enumerate(stages[depth]):
                b = place(prefix + (j,))
                c.path([a, b], color=color, width=0.8)
                if depth < len(stages) - 1:
                    c.point(b, color="ink", r=1.2)
                c.label(b, name, pos="right" if depth == len(stages) - 1 else "above", size=size, gap=2)
                if probs is not None:
                    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                    c.label(m, nf(probs[depth][j]), pos="above" if b[1] >= a[1] else "below",
                            size="scriptsize", gap=1.2)
    out = []
    for p in paths:
        names = tuple(stages[d][j] for d, j in enumerate(p))
        if leaf is not None:
            c.label((leaves[p][0] + 0.5, leaves[p][1]), leaf(names), pos="right", size=size, gap=2)
        out.append((names, leaves[p]))
    assert len(out) == n
    return out


def table(c, rows, at=(0.0, 0.0), cw: float = 0.8, rh: float = 0.55, first: float | None = None,
          size: str = "small", head: bool = True, top: bool = False, shade=()):
    """A table with the top left corner at `at`: rows is a list of rows, each a list of cells (math). The first
    column has the width `first` (default cw) and a light tint when head is True; top tints the first row too.
    shade is a set of (row, column) cells with a stronger tint. Gives back the function that turns (row, column)
    into the centre of that cell."""
    x0, y0 = at
    first = cw if first is None else first
    n = len(rows[0])
    xs = [x0] + [x0 + first + k * cw for k in range(n - 1)] + [x0 + first + (n - 1) * cw]
    w = xs[-1] - x0
    if head:
        c.polygon([(x0, y0), (x0 + first, y0), (x0 + first, y0 - rh * len(rows)), (x0, y0 - rh * len(rows))],
                  fill=tint("accent", 0.88), color=None, layer=FILL)
    if top:
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 - rh), (x0, y0 - rh)],
                  fill=tint("accent", 0.88), color=None, layer=FILL)
    for (i, j) in shade:
        c.polygon([(xs[j], y0 - i * rh), (xs[j + 1], y0 - i * rh), (xs[j + 1], y0 - (i + 1) * rh),
                   (xs[j], y0 - (i + 1) * rh)], fill=tint("accent", 0.65), color=None, layer=FILL)
    for i in range(len(rows) + 1):
        c.path([(x0, y0 - i * rh), (x0 + w, y0 - i * rh)], color="ink", width=0.6)
    for x in xs:
        c.path([(x, y0), (x, y0 - rh * len(rows))], color="ink", width=0.6)
    centre = lambda i, j: ((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * rh)
    for i, row in enumerate(rows):
        assert len(row) == n
        for j, cell in enumerate(row):
            if cell != "":
                c.label(centre(i, j), cell, pos="center", size=size)
    return centre


PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
        5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}


def die(c, centre, n: int, s: float = 0.4, k: float = 1.0):
    """The face of a die with n pips, of side s, centred at `centre`."""
    x, y = centre
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, s / 7, color="ink", width=0.7,
                   fill=tint("accent", k) if k < 1 else None)
    for (a, b) in PIPS[n]:
        c.point((x + a * s / 4, y + b * s / 4), color="ink", r=1.2)


def spinner(c, centre, r: float, parts, start: float = 90.0, pointer: float | None = None, size: str = "small"):
    """A spinner: a circle cut into sectors. parts is a list of (share, name, k): the share of the circle (they add
    up to 1), the name (math) written in the sector and the tint k of the sector (1 for white). pointer is the
    angle of the arrow in degrees, or None for no arrow."""
    import math
    assert sum(Fraction(p[0]) for p in parts) == 1
    a = start
    for share, name, k in parts:
        b = a - 360 * float(Fraction(share))
        pts = [centre] + [(centre[0] + r * math.cos(math.radians(a + (b - a) * t / 30)),
                           centre[1] + r * math.sin(math.radians(a + (b - a) * t / 30))) for t in range(31)]
        c.polygon(pts, fill=tint("accent", k) if k < 1 else None, color="ink", width=0.7)
        m = math.radians((a + b) / 2)
        if name:
            c.label((centre[0] + 0.62 * r * math.cos(m), centre[1] + 0.62 * r * math.sin(m)), name, pos="center",
                    size=size)
        a = b
    if pointer is not None:
        t = math.radians(pointer)
        c.path([centre, (centre[0] + 0.8 * r * math.cos(t), centre[1] + 0.8 * r * math.sin(t))], color="ink",
               width=1.2, arrow="->")
        c.point(centre, color="ink", r=1.6)
