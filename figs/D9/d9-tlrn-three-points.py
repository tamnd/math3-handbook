"""D9, Chapter 5, fig:tlrn-three-points. The cube {-1,1}^3 with the three points that the BLR test reads for one
choice: x = (1, -1, -1), y = (-1, -1, 1) and their product xy = (-1, 1, -1), as in chk:tlrn-opening.

The program checks that xy is the coordinatewise product, that chi_{1,2} passes the test at this pair, and that
-chi_{1,2} fails at it.
"""

from itertools import product
from math import prod

from mhb.figlib import figure, style

PTS = list(product([1, -1], repeat=3))
X, Y = (1, -1, -1), (-1, -1, 1)
XY = tuple(a * b for a, b in zip(X, Y))
assert XY == (-1, 1, -1)


def chi12(z):
    return z[0] * z[1]


assert chi12(X) * chi12(Y) * chi12(XY) == 1
assert prod(-chi12(z) for z in (X, Y, XY)) == -1

EDGES = [(p, p[:i] + (-p[i],) + p[i + 1:]) for p in PTS for i in range(3) if p[i] == 1]
assert len(EDGES) == 12


def P(z):
    """Oblique view: x_1 to the right, x_2 up, x_3 into the page."""
    return (1.25 * z[0] + 0.55 * z[2], 1.05 * z[1] + 0.4 * z[2])


def name(z):
    return "".join("{+}" if t == 1 else "{-}" for t in z)


MARK = {X: "x", Y: "y", XY: "xy"}

ALT = ("A cube drawn in the plane with eight corners, each with a label of three signs. Three corners are filled "
       "and colored: x with the signs plus, minus, minus; y with minus, minus, plus; and xy with minus, plus, minus. "
       "Dashed colored lines join the three marked corners into a triangle. The other five corners are hollow.")


@figure("d9-tlrn-three-points", size=(2.6, 2.3), alt=ALT)
def three(c):
    for p, q in EDGES:
        c.segment(P(p), P(q), color="muted", width=style.CTRL)
    tri = [P(X), P(Y), P(XY)]
    for i in range(3):
        c.segment(tri[i], tri[(i + 1) % 3], color="accent", width=style.VECTOR, dash="dashed")
    for z in PTS:
        ang = {(1, 1): 30, (-1, 1): 150, (-1, -1): 210, (1, -1): 330}[(z[0], z[1])]
        if z in ((1, 1, -1), (-1, -1, 1)):
            ang = 330 if z[0] == 1 else 180
        if z in MARK:
            c.point(P(z), color="accent", r=3.0)
            c.label(P(z), MARK[z] + r"\;" + name(z), pos=ang, gap=7 if z == Y else 4.5, size="footnotesize")
        else:
            c.point(P(z), color="ink", hollow=True, r=2.4)
            c.label(P(z), name(z), pos=ang, gap=4.0, size="footnotesize", color="muted")
