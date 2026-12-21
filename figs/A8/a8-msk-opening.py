"""A8, Chapter 2, fig:msk-opening. The shear over F_2 beside the swap of two coordinates over R.

Left: the four points of F_2^2 under A = [[1, 1], [0, 1]]. The program checks that A^2 = I over F_2, that A keeps the
line {00, 10} and swaps the other two lines, so that the invariant line has no invariant complement. Right: the swap
s(x, y) = (y, x) of R^2. The program checks that s keeps the diagonal line of (1, 1) and the line of (1, -1), that
the projection pi(x, y) = (x, x) onto the diagonal along the y-axis is not s-linear, and that the average
(pi + s pi s)/2 is the projection onto the diagonal along the line of (1, -1).
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure


def shear(v):
    return ((v[0] + v[1]) % 2, v[1])


PTS = list(product((0, 1), repeat=2))
assert all(shear(shear(v)) == v for v in PTS)
LINES = [frozenset({(0, 0), w}) for w in ((1, 0), (0, 1), (1, 1))]
assert [frozenset(shear(v) for v in L) for L in LINES] == [LINES[0], LINES[2], LINES[1]]


def mat(a, v):
    return (a[0][0] * v[0] + a[0][1] * v[1], a[1][0] * v[0] + a[1][1] * v[1])


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


S = [[0, 1], [1, 0]]
PI = [[1, 0], [1, 0]]
assert mul(PI, PI) == PI and mul(S, PI) != mul(PI, S)
BAR = [[Fraction(PI[i][j] + mul(mul(S, PI), S)[i][j], 2) for j in range(2)] for i in range(2)]
assert BAR == [[Fraction(1, 2)] * 2] * 2 and mul(BAR, BAR) == BAR and mul(S, BAR) == mul(BAR, S)
assert mat(BAR, (1, -1)) == (0, 0) and mat(S, (1, -1)) == (-1, 1)
V = (1.6, 0.4)
assert mat(BAR, V) == (1.0, 1.0)

ALT = ("Two panels. Left: the four points 00, 10, 01, 11 of the plane over F 2. The line through 00 and 10 is marked "
       "invariant. A double arrow labeled A joins 01 and 11, so A swaps the other two lines, and the text says no "
       "invariant complement. Right: the real plane with the diagonal line y = x and the line y = -x. The swap s "
       "reflects in the diagonal. A point v, its mirror image s v, and the average of the two projections, which "
       "sends v to the point (1, 1) on the diagonal along the line y = -x.")


@figure("a8-msk-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    s = 2.2
    cols = {LINES[0]: "series1", LINES[1]: "series2", LINES[2]: "series3"}
    for L in LINES:
        w = max(L)
        c.path([(0, 0), (w[0] * s, w[1] * s)], color=cols[L], width=1.4)
    c.text((s / 2, -0.35), "invariant", color="series1", size="footnotesize")
    where = {(0, 0): "below left", (1, 0): "below right", (0, 1): "left", (1, 1): "right"}
    for v in PTS:
        c.point((v[0] * s, v[1] * s), f"{v[0]}{v[1]}", pos=where[v], size="footnotesize")
    arc = [(s * t, s + 0.6 * 4 * t * (1 - t)) for t in [k / 30 for k in range(1, 30)]]
    c.path(arc, color="ink", width=0.8, arrow="<->")
    c.label((s / 2, s + 0.6), "A", pos="above", size="footnotesize")
    c.text((s / 2, -0.85), "no invariant complement", size="footnotesize")
    ox = 8.6
    c.path([(ox - 2.2, -1.0), (ox + 2.2, 3.4)], color="series1", width=1.2)
    c.path([(ox - 1.0, 2.2), (ox + 2.2, -1.0)], color="series2", width=1.2)
    c.segment((ox - 2.4, 1.2), (ox + 2.4, 1.2), color="light", width=0.5)
    c.segment((ox, -1.1), (ox, 3.4), color="light", width=0.5)
    o = (ox, 1.2)
    sc = 1.1
    p = (ox + V[0] * sc, 1.2 + V[1] * sc)
    q = (ox + V[1] * sc, 1.2 + V[0] * sc)
    m = (ox + sc, 1.2 + sc)
    c.point(p, "v", pos="right", size="footnotesize")
    c.point(q, "sv", pos="left", size="footnotesize")
    c.segment(p, q, color="muted", width=0.5, dash="dashed")
    c.point(m, None, color="series1")
    c.label((m[0] + 0.3, m[1]), r"\bar{\pi}v", pos="right", color="series1", size="footnotesize")
    c.point(o, None)
    c.label((ox + 2.3, 3.3), "y = x", pos="right", color="series1", size="footnotesize")
    c.label((ox + 2.3, -0.9), "y = -x", pos="right", color="series2", size="footnotesize")
