"""Helpers for the figures of S6 Decimals and Percent. The name starts with _, so it is not a figure.

The helpers of S5 (strips, squares, number lines, bar models) come first, so that S6 pictures look like S5 pictures.
New helpers for decimals follow: dec() writes an exact decimal, hundred_square() shades hundredths column by column (a
column is a tenth), place_chart() draws a place value chart with a decimal point, and dnumline() is a number line with
decimal labels. Every helper draws from numbers and checks with assert what could go wrong.

Look: outlines in ink, the shaded parts in a medium tint of the accent, the other parts white, so the picture reads in
grey. A second kind of shading is a light tint with a hatch of thin lines. Labels are math at 12 pt (kid size).
"""

from __future__ import annotations

import math
from fractions import Fraction as F

import numpy as np

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.8
THIN = 0.5
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
GREY = tint("muted", 0.8)


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def fr(a, b=None, big: bool = True) -> str:
    """The TeX of a fraction a/b (or of a Fraction), as \\frac for labels."""
    if b is None:
        q = F(a)
        a, b = q.numerator, q.denominator
    return f"\\frac{{{a}}}{{{b}}}" if big else f"\\tfrac{{{a}}}{{{b}}}"


def mixed(q) -> str:
    """The TeX of a mixed number for a Fraction q >= 1, as 2\\frac{1}{4}; a whole number stays whole."""
    q = F(q)
    w, r = divmod(q.numerator, q.denominator)
    if r == 0:
        return str(w)
    return (f"{w}" if w else "") + fr(r, q.denominator)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def hatch(c, x0, y0, x1, y1, step=0.16, color="ink", width=0.35):
    """Thin lines at 45 degrees inside a rectangle: the second kind of shading, so two shadings differ in grey."""
    w, h = x1 - x0, y1 - y0
    t = -h
    while t < w:
        a = (x0 + max(t, 0), y0 + max(-t, 0))
        b = (x0 + min(t + h, w), y0 + min(h, w - t))
        if b[0] - a[0] > 1e-6:
            c.segment(a, b, color=color, width=width)
        t += step


def strip(c, n, shade=(), at=(0.0, 0.0), length=6.0, h=0.8, labels=None, fill=SHADE, size="large",
          hatched=(), outline=LINE):
    """A strip of the given length cut into n equal parts. shade is a number k (the first k parts) or a set of part
    indices. labels is None, "unit" (1/n in each part) or a list of labels. Gives back the x of the cuts."""
    x0, y0 = at
    u = length / n
    idx = set(range(shade)) if isinstance(shade, int) else set(shade)
    hat = set(range(hatched)) if isinstance(hatched, int) else set(hatched)
    xs = [x0 + i * u for i in range(n + 1)]
    assert all(abs((xs[i + 1] - xs[i]) - u) < 1e-9 for i in range(n))
    for i in range(n):
        f = fill if i in idx else (LIGHT if i in hat else "white")
        rect(c, xs[i], y0, xs[i + 1], y0 + h, fill=f, width=outline)
        if i in hat:
            hatch(c, xs[i], y0, xs[i + 1], y0 + h)
        lab = None
        if labels == "unit":
            lab = fr(1, n)
        elif isinstance(labels, (list, tuple)):
            lab = labels[i]
        if lab:
            c.label(((xs[i] + xs[i + 1]) / 2, y0 + h / 2), lab, pos="center", size=size if n < 9 else "normalsize")
    return xs


def cut_strip(c, cuts, shade=(), at=(0.0, 0.0), length=6.0, h=0.8, labels=None, size="large"):
    """A strip cut at the given fractions of its length (cuts between 0 and 1): parts that need not be equal."""
    x0, y0 = at
    pos = [0.0] + sorted(float(t) for t in cuts) + [1.0]
    xs = [x0 + p * length for p in pos]
    for i in range(len(xs) - 1):
        rect(c, xs[i], y0, xs[i + 1], y0 + h, fill=SHADE if i in set(shade) else "white")
        if labels and labels[i]:
            c.label(((xs[i] + xs[i + 1]) / 2, y0 + h / 2), labels[i], pos="center", size=size)
    return xs


def square(c, rows, cols, shade=(), at=(0.0, 0.0), w=3.0, h=None, hatched=(), outline=1.1):
    """A rectangle (a square when h is None) cut into rows x cols equal cells. shade and hatched are sets of
    (row, col) cells, row 0 at the top. Gives back the cell size."""
    h = w if h is None else h
    x0, y0 = at
    cw, ch = w / cols, h / rows
    for r in range(rows):
        for k in range(cols):
            x, y = x0 + k * cw, y0 + h - (r + 1) * ch
            cell = (r, k)
            if cell in shade and cell in hatched:
                rect(c, x, y, x + cw, y + ch, fill=SHADE, width=THIN)
                hatch(c, x, y, x + cw, y + ch)
            elif cell in shade:
                rect(c, x, y, x + cw, y + ch, fill=SHADE, width=THIN)
            elif cell in hatched:
                rect(c, x, y, x + cw, y + ch, fill="white", width=THIN)
                hatch(c, x, y, x + cw, y + ch)
            else:
                rect(c, x, y, x + cw, y + ch, fill="white", width=THIN)
    rect(c, x0, y0, x0 + w, y0 + h, fill=None, width=outline)
    return cw, ch


def cells(rows: range, cols: range) -> set:
    """The set of cells (r, k) of a block of rows and columns."""
    return {(r, k) for r in rows for k in cols}


def pie(c, n, k, at=(0.0, 0.0), r=1.0, shade=None):
    """A round cake or pizza cut into n equal slices with k slices shaded (or the slices in `shade`)."""
    at = np.asarray(at, float)
    idx = set(range(k)) if shade is None else set(shade)
    for i in range(n):
        a0 = 90 - 360 * (i + 1) / n
        a1 = 90 - 360 * i / n
        t = np.radians(np.linspace(a0, a1, max(8, int(120 / n) + 8)))
        pts = [at] + [at + r * np.array([math.cos(x), math.sin(x)]) for x in t]
        c.polygon(pts, color="ink", width=THIN if n > 1 else LINE, fill=SHADE if i in idx else "white")
    c.circle(at, r, color="ink", width=1.1)


def numline(c, lo, hi, denom, y=0.0, unit=4.0, x0=0.0, below="frac", above="whole", every=1, size="large",
            ticks=True, over=0.35, arrows="->", small=None):
    """A number line from lo to hi (numbers) with a tick at each 1/denom; 0 sits at x0 and one whole is `unit`
    long. below: "frac" writes k/denom under each tick (every `every`-th), "none" writes nothing. above: "whole"
    writes the whole numbers over their ticks. Gives back a function from a number to its x."""
    def X(v):
        return x0 + float(F(v) - F(lo)) * unit + 0.0

    c.path([(X(lo) - 0.12, y), (X(hi) + over, y)], color="ink", width=0.7, arrow=arrows)
    steps = int((F(hi) - F(lo)) * denom)
    for i in range(steps + 1):
        v = F(lo) + F(i, denom)
        whole = v.denominator == 1
        if ticks:
            c.segment((X(v), y - (0.17 if whole else 0.11)), (X(v), y + (0.17 if whole else 0.11)), color="ink",
                      width=0.8 if whole else 0.5)
        if below == "frac" and i % every == 0:
            num = v * denom
            c.label((X(v), y - 0.2), fr(int(num), denom), pos="below", size=small or size, gap=1.0)
        if above == "whole" and whole:
            c.label((X(v), y + 0.2), str(int(v)), pos="above", size=size, gap=1.0)
    return X


def hop(c, x_from, x_to, y=0.0, height=0.5, label=None, below=False, color="accent", size="large"):
    """One jump along a number line from x_from to x_to, with an arrow tip and a label over its top."""
    s = -1 if below else 1
    t = np.linspace(0, 1, 40)
    pts = np.stack([x_from + (x_to - x_from) * t, y + s * 4 * height * t * (1 - t)], axis=1)
    c.path(pts[1:-1], color=color, width=1.0, arrow="->")
    if label:
        c.label(((x_from + x_to) / 2, y + s * height), label, pos="below" if below else "above", color=color,
                gap=1.5, size=size)


def dot(c, x, y=0.0, label=None, pos="above", hollow=False, size="large"):
    c.point((x, y), label=label, pos=pos, color="accent", hollow=hollow, r=2.6, size=size)


def counters(c, n, marked=(), at=(0.0, 0.0), cols=None, step=0.75, r=0.27):
    """n counters in rows of `cols`; the counters with an index in `marked` are full, the rest are rings."""
    cols = cols or n
    idx = set(range(marked)) if isinstance(marked, int) else set(marked)
    pts = []
    for i in range(n):
        p = (at[0] + (i % cols) * step, at[1] - (i // cols) * step)
        sk.counter(c, p, r, "full" if i in idx else "ring")
        pts.append(p)
    return pts


def bar_model(c, parts, labels=None, at=(0.0, 0.0), unit=1.0, h=0.7, shade=(), total="", size="large",
              under=None):
    """A bar of equal or unequal units: parts are lengths; shade is a set of part indices. total is the label of a
    brace over the whole bar; under is a list of (i, j, label): a brace under the parts i to j-1."""
    x0, y0 = at
    xs = [x0]
    for p in parts:
        xs.append(xs[-1] + p * unit)
    idx = set(shade)
    for i in range(len(parts)):
        rect(c, xs[i], y0, xs[i + 1], y0 + h, fill=SHADE if i in idx else "white")
        if labels and labels[i]:
            c.label(((xs[i] + xs[i + 1]) / 2, y0 + h / 2), labels[i], pos="center", size=size)
    if total:
        c.brace((x0, y0 + h + 0.1), (xs[-1], y0 + h + 0.1), total, size=size)
    for i, j, lab in (under or []):
        c.brace((xs[j], y0 - 0.1), (xs[i], y0 - 0.1), lab, size=size)
    return xs


# Decimals


def dec(v, places=None) -> str:
    """The exact decimal of a number with a terminating decimal (a Fraction, int or str), as '0.25'. places pads with
    zeros on the right ('0.50'). A number with no exact decimal raises an AssertionError."""
    q = F(v)
    d = q.denominator
    k = 0
    while d % 10 and d != 1 or d % 10 == 0:
        if d % 10 == 0:
            d //= 10
            k += 1
        elif d % 2 == 0:
            d //= 2
            k += 1
        elif d % 5 == 0:
            d //= 5
            k += 1
        else:
            break
    assert d == 1, f"{v} has no exact decimal"
    if places is not None:
        assert places >= k
        k = places
    sign = "-" if q < 0 else ""
    q = abs(q)
    n = q * 10 ** k
    assert n.denominator == 1
    n = int(n)
    whole, frac = divmod(n, 10 ** k)
    return sign + (f"{whole}.{frac:0{k}d}" if k else str(whole))


def hundred_square(c, n, at=(0.0, 0.0), w=3.0, hatched=0, start=0, outline=1.1):
    """A square of 10 x 10 cells, the whole. The cells start..start+n-1 are shaded, counted down each column from the
    left, so a full column is a tenth. The next `hatched` cells are hatched. Gives back the cell size."""
    assert 0 <= start and start + n + hatched <= 100
    x0, y0 = at
    s = w / 10
    for i in range(100):
        col, row = divmod(i, 10)
        x, y = x0 + col * s, y0 + w - (row + 1) * s
        if start <= i < start + n:
            rect(c, x, y, x + s, y + s, fill=SHADE, width=THIN)
        elif start + n <= i < start + n + hatched:
            rect(c, x, y, x + s, y + s, fill=LIGHT, width=THIN)
            hatch(c, x, y, x + s, y + s, step=0.1)
        else:
            rect(c, x, y, x + s, y + s, fill="white", width=THIN)
    rect(c, x0, y0, x0 + w, y0 + w, fill=None, width=outline)
    return s


def place_chart(c, heads, rows, at=(0.0, 0.0), cw=1.5, ch=0.75, point_after=None, size="large", head_size="normalsize"):
    """A place value chart: a row of headings (heads, words) and rows of digits (strings, '' for an empty cell). When
    point_after is the index of a column, a large decimal point sits on the line after that column in each row.
    Gives back the x of the column borders."""
    x0, y0 = at
    ncol = len(heads)
    xs = [x0 + i * cw for i in range(ncol + 1)]
    nrow = len(rows)
    top = y0 + (nrow + 1) * ch
    for j, hd in enumerate(heads):
        rect(c, xs[j], top - ch, xs[j + 1], top, fill=LIGHT, width=THIN)
        c.text(((xs[j] + xs[j + 1]) / 2, top - ch / 2), hd, pos="center", size=head_size)
    for r, row in enumerate(rows):
        assert len(row) == ncol
        yb = top - (r + 2) * ch
        for j, dgt in enumerate(row):
            rect(c, xs[j], yb, xs[j + 1], yb + ch, fill="white", width=THIN)
            if dgt != "":
                c.label(((xs[j] + xs[j + 1]) / 2, yb + ch / 2), str(dgt), pos="center", size=size)
        if point_after is not None:
            c.circle((xs[point_after + 1], yb + 0.16), 0.07, color="ink", width=0.5, fill="ink")
    rect(c, x0, top - (nrow + 1) * ch, xs[-1], top, fill=None, width=LINE)
    return xs


def dnumline(c, lo, hi, step, y=0.0, unit=4.0, x0=0.0, label_every=1, size="large", small="normalsize", ticks=True,
             over=0.35, places=None, major=None):
    """A number line from lo to hi with a tick at each step (numbers as str or Fraction, such as '0.1'), the decimal
    under every `label_every`-th tick. Ticks at multiples of `major` (default 1) are long. Gives back the map from a
    number to its x."""
    lo, hi, step = F(lo), F(hi), F(step)
    major = F(major) if major is not None else F(1)

    def X(v):
        return x0 + float(F(v) - lo) * unit

    c.path([(X(lo) - 0.12, y), (X(hi) + over, y)], color="ink", width=0.7, arrow="->")
    n = (hi - lo) / step
    assert n.denominator == 1
    for i in range(int(n) + 1):
        v = lo + i * step
        big = (v / major).denominator == 1
        if ticks:
            c.segment((X(v), y - (0.17 if big else 0.11)), (X(v), y + (0.17 if big else 0.11)), color="ink",
                      width=0.8 if big else 0.5)
        if i % label_every == 0:
            c.label((X(v), y - 0.2), dec(v, places), pos="below", size=size if big else small, gap=1.0)
    return X
