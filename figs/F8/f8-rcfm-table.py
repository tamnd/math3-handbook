"""F8 Chapter 6, fig:rcfm-table. The graphs of x, x - 1 and x^2 - x with the five cells of their sign table.

The program computes the roots 0 and 1, the five cells and the signs of the three polynomials on each cell, at a
point of the cell, and checks the row of x^2 - x: +, 0, -, 0, +.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

POLYS = [("x", lambda x: x), ("x - 1", lambda x: x - 1), ("x^2 - x", lambda x: x * x - x)]
CELLS = [Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(3, 2)]          # a point of each cell, left to right


def sign(v):
    return (v > 0) - (v < 0)


TABLE = [[sign(f(x)) for _, f in POLYS] for x in CELLS]
assert [row[2] for row in TABLE] == [1, 0, -1, 0, 1]
assert TABLE == [[-1, -1, 1], [0, -1, 0], [1, -1, -1], [1, 0, 0], [1, 1, 1]]

ALT = ("Three graphs over x from -0.6 to 1.6: the line y = x, the line y = x - 1 and the parabola y = x squared "
       "minus x, which is negative between 0 and 1. Below the axis the five cells are marked: the interval to the "
       "left of 0, the point 0, the interval from 0 to 1, the point 1 and the interval to the right of 1. Under the "
       "cells stand the signs of x squared minus x: plus, 0, minus, 0, plus.")

TXT = {1: "+", -1: "-", 0: "0"}


@figure("f8-rcfm-table", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def table(c):
    c.axes(-0.6, 1.6, -1.6, 1.6, xticks=(), yticks=(-1, 1), zero="", halo=("y-1",))
    ends = {"x": (1.6, 1.6), "x - 1": (1.6, 0.6), "x^2 - x": (1.6, 0.96)}
    for k, (name, f) in enumerate(POLYS):
        c.function(lambda x, f=f: float(f(Q(x))), -0.6, 1.6, n=120, color=f"series{k + 1}",
                   width=1.2 if k == 2 else 0.9)
        x, y = ends[name]
        c.label((x, y), name, pos="right", size="footnotesize", color=f"series{k + 1}")
    yc, ys = -2.05, -2.4
    c.segment((-0.6, yc), (1.6, yc), color="muted", width=0.5)
    for x in (0, 1):
        if x:
            c.helper((x, 0), (x, yc))
        c.point((x, yc), r=2.0)
        c.label((x, 0), str(x), pos="below left" if x == 0 else "below right", size="footnotesize", gap=2)
    for x, row in zip(CELLS, TABLE):
        c.label((float(x), ys), TXT[row[2]], pos="center", size="footnotesize")
    c.label((-0.7, ys), "x^2 - x", pos="left", size="footnotesize", color="series3")
