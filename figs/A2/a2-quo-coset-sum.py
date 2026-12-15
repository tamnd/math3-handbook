"""A2, Chapter 2, fig:quo-coset-sum. The sum of two cosets does not depend on the representatives.

W is the line spanned by d = (1, 1) in R^2. The coset u + W is taken with the representatives u = (2, -0.4) and
u' = u - 0.7 d; the coset v + W with v = (-1, 0.6) and v' = v + 1.4 d. The sums u + v and u' + v' differ by 0.7 d, a
vector of W, so they end on the same line (u + v) + W. The program checks this.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

D = np.array([1.0, 1.0])
U = np.array([2.0, -0.4])
U2 = U - 0.7 * D
V = np.array([-1.0, 0.6])
V2 = V + 1.4 * D
S, S2 = U + V, U2 + V2
assert np.allclose(S2 - S, 0.7 * D)
assert abs((S - U)[1] - (S - U)[0]) > 0.5 and abs((S - V)[1] - (S - V)[0]) > 0.5   # three different lines
X0, X1, Y0, Y1 = -2.2, 2.6, -1.4, 2.4


def coset(p):
    """The part of the line p + t d inside the window."""
    ts = np.linspace(-6, 6, 4001)
    pts = p + ts[:, None] * D
    keep = (pts[:, 0] >= X0) & (pts[:, 0] <= X1) & (pts[:, 1] >= Y0) & (pts[:, 1] <= Y1)
    return pts[keep]


ALT = ("Three parallel lines of slope 1: u + W through u, v + W through v, and (u + v) + W. Two representatives are "
       "marked on each of the first two lines. The arrows u + v and u' + v' from the origin end at two different "
       "points of the third line.")


@figure("a2-quo-coset-sum", size=(WIDE, 2.6), alt=ALT)
def coset_sum(c):
    c.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="y", xticks=(), yticks=())
    for p, col, name, end, pos in [(U, "series1", "u + W", 0, "left"), (V, "series2", "v + W", -1, "right"),
                                   (S, "series3", "(u + v) + W", -1, "right")]:
        pts = coset(p)
        c.path(pts, color=col, width=style.VECTOR)
        c.label(pts[end], name, pos=pos, color=col, size="footnotesize")
    c.point(U, "u", pos="right", color="series1")
    c.point(U2, "u'", pos="right", color="series1")
    c.point(V, "v", pos="left", color="series2")
    c.point(V2, "v'", pos="left", color="series2")
    c.arrow((0, 0), S, color="series3", label="u + v", pos="below right")
    c.arrow((0, 0), S2, color="series3", label="u' + v'", pos="above left")
