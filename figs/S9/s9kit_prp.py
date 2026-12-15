"""Kit for S9 Chapter 9 (proportional relationships): a small graph that can sit anywhere on a canvas, and the values
y / x printed under the columns of a ratio table."""

from __future__ import annotations

from fractions import Fraction

from _s9 import nf


def graph_at(c, at, xmax: float, ymax: float, xstep: float, ystep: float, sx: float, sy: float, xname: str = "",
             yname: str = ""):
    """A grid with axes and tick numbers whose origin is at the canvas point `at`. Gives back P(x, y), the canvas
    point of the graph point (x, y)."""
    x0, y0 = at
    P = lambda x, y: (x0 + float(x) * sx, y0 + float(y) * sy)  # noqa: E731
    nx, ny = round(xmax / xstep), round(ymax / ystep)
    for i in range(nx + 1):
        c.path([P(i * xstep, 0), P(i * xstep, ymax)], color="light", width=0.4, layer=0)
        if i:
            c.label(P(i * xstep, 0), nf(Fraction(i * xstep).limit_denominator(100)), pos="below",
                    size="footnotesize", gap=2.5)
    for j in range(ny + 1):
        c.path([P(0, j * ystep), P(xmax, j * ystep)], color="light", width=0.4, layer=0)
        if j:
            c.label(P(0, j * ystep), nf(Fraction(j * ystep).limit_denominator(100)), pos="left",
                    size="footnotesize", gap=2.5)
    c.label(P(0, 0), "0", pos="below left", size="footnotesize", gap=2.5)
    c.path([P(0, 0), (x0 + xmax * sx + 0.4, y0)], color="ink", width=0.5, arrow="->")
    c.path([P(0, 0), (x0, y0 + ymax * sy + 0.4)], color="ink", width=0.5, arrow="->")
    if xname:
        c.text((x0 + xmax * sx / 2, y0 - 0.75), xname, pos="center", size="small")
    if yname:
        c.text((x0, y0 + ymax * sy + 0.65), yname, pos="right", size="small")
    return P


def values_under(c, xs, pairs, y: float, color: str = "ink"):
    """Under each column of a ratio table (its middle at xs[i]), the division y / x of its pair (x, y)."""
    for x, (a, b) in zip(xs, pairs):
        q = Fraction(b) / Fraction(a)
        c.label((x, y), f"{nf(b)} \\div {nf(a)} = {nf(q)}", pos="below", size="footnotesize", gap=2.0, color=color)
