"""A7, Chapter 4, fig:pdec-two-decompositions. Two primary decompositions of (x^2, xy) in k[x, y].

Left: (x) and (x^2, y). Right: (x) and (x^2, x + y). Both components at the origin have length 2. Modulo (x^2, y)
the ring is k[x]/(x^2) with f going to f(0) + f_x(0) x; modulo (x^2, x + y) it is k[x]/(x^2) through y = -x, with
f going to f(0) + (f_x - f_y)(0) x. So each is the set of f with f(0) = 0 and a derivative at 0 that vanishes, along
(1, 0) and along (1, -1). The program writes each ideal, cut down to degree at most 4, as the solutions of linear
conditions on the coefficients, and checks that both intersections with (x) give (x^2, xy) in each degree.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

D = 4
MONS = [(a, b) for a in range(D + 1) for b in range(D + 1) if a + b <= D]
IDX = {m: i for i, m in enumerate(MONS)}


def row(coefs):
    r = np.zeros(len(MONS))
    for m, v in coefs.items():
        r[IDX[m]] = v
    return r


LINE = [row({(0, b): 1}) for b in range(D + 1)]                 # (x): no pure powers of y
LEFT = [row({(0, 0): 1}), row({(1, 0): 1})]                     # f(0) = 0 and f_x(0) = 0
RIGHT = [row({(0, 0): 1}), row({(1, 0): 1, (0, 1): -1})]        # f(0) = 0 and (f_x - f_y)(0) = 0


def solutions(conds):
    """A basis of the space of coefficient vectors that satisfy the conditions, as the rows of a matrix."""
    m = np.array(conds)
    _, s, vt = np.linalg.svd(m)
    rank = int((s > 1e-9).sum())
    return vt[rank:]


I = [m for m in MONS if m[0] >= 2 or (m[0] >= 1 and m[1] >= 1)]   # the monomials of (x^2, xy)
for side in (LEFT, RIGHT):
    sol = solutions(LINE + side)
    assert len(sol) == len(I)
    span = np.array([row({m: 1}) for m in I])
    assert np.linalg.matrix_rank(np.vstack([sol, span])) == len(I)
assert np.linalg.matrix_rank(np.vstack(LEFT + RIGHT)) == 3        # the two fat points differ

ALT = ("Two panels with the same vertical line x = 0, drawn thick. Left, labeled (x) meet (x^2, y): at the origin a "
       "dot with a short double arrow along the horizontal axis. Right, labeled (x) meet (x^2, y + x): at the origin "
       "a dot with a short double arrow along the dashed diagonal line y = -x.")

COL = "accent"
R = 1.0
A = 0.45


@figure("a7-pdec-two-decompositions", size=(WIDE * 0.95, 2.0), panels=2, alt=ALT)
def two(left, right):
    for c, d, name in ((left, (1, 0), "(x) \\cap (x^2, y)"), (right, (0.7071, -0.7071), "(x) \\cap (x^2, y + x)")):
        c.segment((-R, 0), (R, 0), color="muted", width=0.4)
        c.curve([(0, -R), (0, R)], color=COL)
        c.arrow((-A * d[0], -A * d[1]), (A * d[0], A * d[1]), color=tint(COL, 0.4), width=0.8, both=True)
        c.point((0, 0), color=COL, r=2.0)
        c.label((0, -R), name, pos="below", size="footnotesize")
    right.path([(-0.8, 0.8), (0.8, -0.8)], color="muted", width=0.4, dash="dashed")
    right.label((0.8, -0.8), "y = -x", pos="right", size="scriptsize", color="muted")
