"""Helpers for the figures of S9 Ratio and Rate.

Each helper draws on a Canvas of mhb.figlib, in the units of the canvas (one unit is about a centimetre at print
size), and computes every position from the numbers of the mathematics. A helper asserts the fact that its picture
shows: the pairs of a double number line or of a ratio table are in one ratio, the points of a graph of y = kx lie
on one line through 0. So a picture can never disagree with the text that uses it.

Shapes carry the meaning, so that a figure reads in grey: the marked pair of a double number line is a filled dot
with a vertical dashed link, an unknown is a "?" in a white box, the first quantity of a bar model is a tint of the
accent and the second is white.
"""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import tint
from mhb.figlib import school as s

TINT = 0.78          # the fill of the first quantity of a bar model
LINE = 0.8           # outlines of bars and cells, in points


# ---------------------------------------------------------------------------------------------------- numbers
def nf(v) -> str:
    """A number as the text prints it: 12, 2.5, 0.75; a Fraction that is not a short decimal as \\tfrac{a}{b}."""
    if isinstance(v, str):
        return v
    q = Fraction(v).limit_denominator(10000) if isinstance(v, float) else Fraction(v)
    if q.denominator == 1:
        n = q.numerator
        return f"{n:,}".replace(",", "{,}") if abs(n) >= 10000 else str(n)
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return f"{float(q):.6f}".rstrip("0").rstrip(".")
    sign = "-" if q < 0 else ""
    return f"{sign}\\tfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def same_ratio(pairs) -> Fraction:
    """The common value b / a of the pairs (a, b), with a check that it is the same for each pair (a = 0 only with
    b = 0)."""
    k = None
    for a, b in pairs:
        a, b = Fraction(a), Fraction(b)
        if a == 0:
            assert b == 0, f"the pair ({a}, {b}) is not in the ratio of the others"
            continue
        if k is None:
            k = b / a
        assert b / a == k, f"the pair ({a}, {b}) is not in the ratio {k}"
    return k


# ---------------------------------------------------------------------------------------------------- double number line
def double_line(c, top, bottom, length: float = 9.0, y: float = 0.0, gap: float = 1.3, names=("", ""),
                marked=(), top_labels=None, bottom_labels=None, top_end=None, check: bool = True,
                size: str = "normalsize", link_all: bool = False):
    """A double number line: two lines, one above the other, with 0 over 0, and a tick on each line for each pair
    (top[i], bottom[i]). The pair sits at x = top[i] / top_end * length, so equal steps on one line are equal steps
    on the other. The pairs must be in one ratio (check=True). marked: the indexes of the pairs to stress, with an
    accent dot on each line and a dashed link. top_labels and bottom_labels replace the printed numbers (a "?" for
    an unknown, "" for none). names: the words at the left end of each line. Gives back the x of each pair."""
    if check:
        same_ratio(zip(top, bottom))
    top_end = Fraction(top_end if top_end is not None else max(top))
    yt, yb = y + gap / 2, y - gap / 2
    over = 0.45
    for yy in (yt, yb):
        c.path([(0, yy), (length + over, yy)], color="ink", width=0.6, arrow="->")
    xs = []
    for i, (a, b) in enumerate(zip(top, bottom)):
        x = float(Fraction(a) / top_end) * length
        xs.append(x)
        tl = top_labels[i] if top_labels is not None else nf(a)
        bl = bottom_labels[i] if bottom_labels is not None else nf(b)
        for yy, lab, where in ((yt, tl, "above"), (yb, bl, "below")):
            c.path([(x, yy - 0.12), (x, yy + 0.12)], color="ink", width=0.6)
            if lab == "?":
                unknown(c, (x, yy + (0.42 if where == "above" else -0.42)))
            elif lab:
                c.label((x, yy), lab, pos=where, size=size, gap=4.5,
                        color="accent" if i in marked else "ink")
        if i in marked:
            c.point((x, yt), color="accent", r=2.4)
            c.point((x, yb), color="accent", r=2.4)
            c.path([(x, yb), (x, yt)], color="accent", width=0.6, dash="dashed")
        elif link_all:
            c.path([(x, yb), (x, yt)], color="muted", width=0.4, dash="dotted")
    for yy, name in ((yt, names[0]), (yb, names[1])):
        if name:
            c.text((-0.25, yy), name, pos="left", size=size)
    return xs


def unknown(c, p, w: float = 0.42, h: float = 0.42):
    """A white box with a question mark: the number that a problem asks for."""
    x, y = p
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
              color="ink", width=0.6, fill="white")
    c.text((x, y), "?", size="normalsize")


# ---------------------------------------------------------------------------------------------------- ratio tables
def ratio_table(c, names, columns, cell=(1.25, 0.75), at=(0, 0), name_w: float = 2.6, marked=(), labels=None,
                ops_top=(), ops_bottom=(), check: bool = True, size: str = "normalsize"):
    """A ratio table: a column of names on the left, then one column for each pair of `columns` (a list of tuples,
    one entry for each name). All columns must be in one ratio (check=True, for tables of two rows and more).
    marked: the indexes of the columns to stress (a tint of the accent). labels[i][r] replaces a printed number ("?"
    for an unknown). ops_top and ops_bottom: (i, j, text) for an arrow from column i to column j over the top row or
    under the bottom row, as (0, 1, r"\\times 2"). Gives back the x of the middle of each column."""
    if check:
        for r in range(1, len(names)):
            same_ratio([(col[0], col[r]) for col in columns])
    w, h = cell
    x0, y0 = at
    rows = len(names)
    top = y0 + rows * h
    xs = []
    for r, name in enumerate(names):
        yy = top - (r + 1) * h
        c.polygon([(x0, yy), (x0 + name_w, yy), (x0 + name_w, yy + h), (x0, yy + h)], color="ink", width=LINE,
                  fill=tint("muted", 0.88))
        c.text((x0 + 0.15, yy + h / 2), name, pos="right", size=size)
    for i, col in enumerate(columns):
        xa = x0 + name_w + i * w
        xs.append(xa + w / 2)
        for r in range(rows):
            yy = top - (r + 1) * h
            fill = tint("accent", 0.8) if i in marked else "white"
            c.polygon([(xa, yy), (xa + w, yy), (xa + w, yy + h), (xa, yy + h)], color="ink", width=LINE, fill=fill)
            lab = labels[i][r] if labels is not None and labels[i] is not None else nf(col[r])
            if lab == "?":
                unknown(c, (xa + w / 2, yy + h / 2), w=0.5, h=0.5)
            elif lab:
                c.label((xa + w / 2, yy + h / 2), lab, pos="center", size=size)
    for ops, yy, sign in ((ops_top, top, 1), (ops_bottom, y0, -1)):
        for i, j, text in ops:
            hop(c, xs[i], xs[j], yy + sign * 0.1, text, up=sign > 0)
    return xs


def hop(c, xa: float, xb: float, y: float, text: str, up: bool = True, rise: float = 0.5, color: str = "accent"):
    """A curved arrow from x = xa to x = xb at the height y, bowed up (or down) as a half ellipse of height rise,
    with its label (math) at the top."""
    import math
    sgn = 1 if up else -1
    mid, half = (xa + xb) / 2, (xb - xa) / 2
    shrink = 0.85
    pts = [(mid - shrink * half * math.cos(t), y + sgn * rise * math.sin(t))
           for t in [math.pi * k / 24 for k in range(25)]]
    c.path(pts, color=color, width=0.8, arrow="->")
    c.label((mid, y + sgn * rise), text, pos="above" if up else "below", color=color, gap=1.5)


# ---------------------------------------------------------------------------------------------------- bar models
def ratio_bars(c, rows, unit: float = 0.9, h: float = 0.62, at=(0, 0), gap: float = 0.32, unit_label: str = "",
               totals=(), name_size: str = "normalsize", fills=None, whole: str = ""):
    """A bar model of a ratio: one bar of equal unit boxes for each quantity, as rows = [("flour", 3), ("eggs", 2)].
    Each box is one part of the ratio, so the boxes of all bars have the same size. unit_label: the text in each box
    (as "?" or "40"). totals[i]: the text of a brace at the right end of bar i (or ""). whole: the text of a brace on
    the right that spans all bars. Gives back the y of the middle of each bar."""
    x0, y0 = at
    ys = []
    for r, (name, n) in enumerate(rows):
        yy = y0 - r * (h + gap)
        ys.append(yy + h / 2)
        fill = (fills[r] if fills else (tint("accent", TINT) if r == 0 else "white"))
        for k in range(n):
            xa = x0 + k * unit
            c.polygon([(xa, yy), (xa + unit, yy), (xa + unit, yy + h), (xa, yy + h)], color="ink", width=LINE,
                      fill=fill)
            if unit_label:
                c.label((xa + unit / 2, yy + h / 2), unit_label, pos="center", size="normalsize")
        if name:
            c.text((x0 - 0.2, yy + h / 2), name, pos="left", size=name_size)
        if r < len(totals) and totals[r]:
            c.brace((x0 + n * unit + 0.12, yy + h), (x0 + n * unit + 0.12, yy), totals[r], size="normalsize")
    if whole:
        right = x0 + max(n for _, n in rows) * unit + (1.0 if any(totals) else 0.15)
        bottom = y0 - (len(rows) - 1) * (h + gap)
        c.brace((right, y0 + h), (right, bottom), whole, size="normalsize")
    return ys


# ---------------------------------------------------------------------------------------------------- percent
def hundred_grid(c, n: int, at=(0, 0), cell: float = 0.32, color: str = "accent"):
    """A square of 10 by 10 cells with the first n cells shaded, column by column from the left, so that n = 37
    shows 3 full columns and 7 cells. The cells of the shaded part have a tint and a dot, so they read in grey."""
    assert 0 <= n <= 100
    x0, y0 = at
    for k in range(100):
        col, row = divmod(k, 10)
        xa, ya = x0 + col * cell, y0 + (9 - row) * cell
        on = k < n
        c.polygon([(xa, ya), (xa + cell, ya), (xa + cell, ya + cell), (xa, ya + cell)], color="muted", width=0.4,
                  fill=tint(color, 0.55) if on else "white")
    c.polygon([(x0, y0), (x0 + 10 * cell, y0), (x0 + 10 * cell, y0 + 10 * cell), (x0, y0 + 10 * cell)],
              color="ink", width=0.8)


def percent_bar(c, whole, shade, marks=(), length: float = 9.0, h: float = 0.6, at=(0, 0), labels=None,
                pct_labels=None, size: str = "normalsize"):
    """A percent bar: a bar for the whole amount, with 0 % to 100 % over it and 0 to the whole under it, and the
    part from 0 to `shade` percent tinted. marks: the percents that get a tick and two labels. labels[p] and
    pct_labels[p] replace the printed amount and percent of the mark p ("?" for an unknown)."""
    x0, y0 = at
    whole = Fraction(whole)
    c.polygon([(x0, y0), (x0 + length, y0), (x0 + length, y0 + h), (x0, y0 + h)], color="ink", width=LINE,
              fill="white")
    xs = x0 + float(Fraction(shade) / 100) * length
    if shade:
        c.polygon([(x0, y0), (xs, y0), (xs, y0 + h), (x0, y0 + h)], color="ink", width=LINE,
                  fill=tint("accent", 0.6))
    for p in sorted(set([0, 100, *marks])):
        x = x0 + float(Fraction(p) / 100) * length
        c.path([(x, y0 - 0.1), (x, y0 + h + 0.1)], color="ink", width=0.6)
        pl = (pct_labels or {}).get(p, f"{nf(p)}\\%")
        al = (labels or {}).get(p, nf(whole * Fraction(p) / 100))
        for lab, pos, yy in ((pl, "above", y0 + h + 0.1), (al, "below", y0 - 0.1)):
            if lab == "?":
                unknown(c, (x, yy + (0.35 if pos == "above" else -0.35)))
            elif lab:
                c.label((x, yy), lab, pos=pos, size=size, gap=2.5)


# ---------------------------------------------------------------------------------------------------- graphs
def proportional_graph(c, xs, k, xmax: float, ymax: float, xstep: float, ystep: float, sx: float = 1.0,
                       sy: float = 1.0, xname: str = "", yname: str = "", line: bool = True, marked=(),
                       labels: bool = False):
    """A graph of y = k x on a grid: axes from 0 to xmax and 0 to ymax with ticks every xstep and ystep, the points
    (x, k x) for x in xs, and the line through 0 when `line`. sx and sy are the lengths of one unit of x and of y on
    the canvas. xname and yname are words under the x axis and over the y axis. Gives back the points."""
    k = Fraction(k)
    pts = [(Fraction(x), k * Fraction(x)) for x in xs]
    for x, y in pts:
        assert y == k * x
    P = lambda x, y: (float(x) * sx, float(y) * sy)  # noqa: E731
    nx, ny = round(xmax / xstep), round(ymax / ystep)
    for i in range(nx + 1):
        c.path([P(i * xstep, 0), P(i * xstep, ymax)], color="light", width=0.4, layer=0)
    for j in range(ny + 1):
        c.path([P(0, j * ystep), P(xmax, j * ystep)], color="light", width=0.4, layer=0)
    c.path([P(0, 0), (xmax * sx + 0.4, 0)], color="ink", width=0.5, arrow="->")
    c.path([P(0, 0), (0, ymax * sy + 0.4)], color="ink", width=0.5, arrow="->")
    for i in range(1, nx + 1):
        c.label(P(i * xstep, 0), nf(Fraction(i * xstep).limit_denominator(1000)), pos="below", size="footnotesize",
                gap=2.5)
    for j in range(1, ny + 1):
        c.label(P(0, j * ystep), nf(Fraction(j * ystep).limit_denominator(1000)), pos="left", size="footnotesize",
                gap=2.5)
    c.label(P(0, 0), "0", pos="below left", size="footnotesize", gap=2.5)
    if xname:
        c.text((xmax * sx / 2, -0.75), xname, pos="center", size="small")
    if yname:
        c.text((0, ymax * sy + 0.75), yname, pos="right", size="small")
    if line:
        xe = min(Fraction(xmax), Fraction(ymax) / k) if k > 0 else Fraction(xmax)
        c.curve([P(0, 0), P(xe, k * xe)], color="accent")
    for i, (x, y) in enumerate(pts):
        c.point(P(x, y), color="accent" if i in marked or not marked else "ink", r=2.2)
        if labels:
            c.label(P(x, y), f"({nf(x)},\\,{nf(y)})", pos="above left", size="footnotesize")
    return pts
