"""Helpers for the figures of S6 Chapter 11 (line graphs). It has no @figure, so it draws nothing by itself.

frame() draws the grid, the two axes, the scales and the axis names of a line graph; plot() puts the points of a table
on the grid and joins them with straight lines. The numbers on the vertical scale come from dec(), so they are exact.
"""

from fractions import Fraction as F

from _s6 import LINE, dec


def frame(c, xticks, y_lo, y_hi, y_step, label_every=1, w=6.0, h=3.0, xname="", yname="", brk=False,
          size="normalsize", places=None, xmath=True):
    """A grid with one column line for each mark across (equal gaps) and one row line for each step from y_lo to y_hi.
    Every label_every-th row gets its number. brk=True draws a zigzag at the foot of the vertical axis, for a scale
    that does not start at 0. Gives back X(i) for the i-th mark across (i may be a half) and Y(v) for a value v."""
    y_lo, y_hi, y_step = F(y_lo), F(y_hi), F(y_step)
    n = (y_hi - y_lo) / y_step
    assert n.denominator == 1 and n > 0
    n = int(n)
    m = len(xticks)
    gap = w / m

    def X(i):
        return gap * (float(i) + 0.5)

    def Y(v):
        return float((F(v) - y_lo) / (y_hi - y_lo)) * h

    for k in range(n + 1):
        y = Y(y_lo + k * y_step)
        c.segment((0, y), (w, y), color="light", width=0.4)
    for i in range(m):
        c.segment((X(i), 0), (X(i), h), color="light", width=0.4)
    c.path([(0, h + 0.35), (0, 0), (w + 0.3, 0)], color="ink", width=LINE, arrow="<->")
    if brk:
        c.path([(0, 0.06), (-0.1, 0.12), (0.1, 0.22), (-0.1, 0.32), (0, 0.38)], color="ink", width=LINE)
    for k in range(n + 1):
        v = y_lo + k * y_step
        y = Y(v)
        c.segment((-0.08, y), (0, y), color="ink", width=0.6)
        if k % label_every == 0:
            c.label((-0.12, y), dec(v, places), pos="left", size=size, gap=1.0)
    for i, t in enumerate(xticks):
        c.segment((X(i), 0), (X(i), -0.08), color="ink", width=0.6)
        if t != "":
            c.label((X(i), -0.12), t, pos="below", size=size, gap=1.0, math=xmath)
    if xname:
        c.text((w / 2, -0.7), xname, pos="center", size=size)
    if yname:
        c.text((0.1, h + 0.5), yname, pos="right", size=size)
    return X, Y


def plot(c, X, Y, values, join=True, color="accent", r=2.4):
    """The points (i, values[i]) for the values that are not None, joined in order by straight lines when join is True.
    Gives back the points."""
    pts = [(X(i), Y(v)) for i, v in enumerate(values) if v is not None]
    if join:
        c.path(pts, color=color, width=1.4)
    for p in pts:
        c.point(p, color=color, r=r)
    return pts
