"""A3, Chapter 3, fig:hom-det-level-sets. The cosets of SL_2(R) as the level sets of the determinant.

Two invertible matrices A and B lie in the same coset of SL_2(R) exactly when det A = det B. On the diagonal matrices
diag(a, b) the determinant is ab, so the cosets meet the plane of (a, b) in the hyperbolas ab = c. The program checks
that a point on each drawn curve has the right determinant, and that diag(2, 1) and diag(1, 2) lie on one curve.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LEVELS = [(1.0, "series1", 1.6), (2.0, "series3", 0.8), (0.5, "series3", 0.8),
          (-1.0, "series2", 1.0), (-2.0, "series2", 0.6), (-0.5, "series2", 0.6)]
M = 2.6
assert 2 * 1 == 1 * 2


def branch(c0, sign):
    a = sign * np.linspace(abs(c0) / M, M, 80)
    return [(x, c0 / x) for x in a]


for c0, _, _ in LEVELS:
    for sign in (1, -1):
        for x, y in branch(c0, sign):
            assert abs(x * y - c0) < 1e-9

ALT = ("Axes a and b from minus 2.6 to 2.6, both drawn dashed since a matrix with a zero on the diagonal is not "
       "invertible. Hyperbolas a b = c fill the four quadrants: a thick blue pair for c = 1, which is SL 2 on the "
       "diagonal, thin teal pairs for c = 2 and c = 1/2, and orange pairs in the other two quadrants for c = -1, -2 "
       "and -1/2.")


@figure("a3-hom-det-level-sets", size=(WIDE, 3.2), alt=ALT)
def levels(c):
    c.view(-M, M, -M, M)
    c.segment((-M, 0), (M, 0), color="muted", width=0.6, dash="dashed")
    c.segment((0, -M), (0, M), color="muted", width=0.6, dash="dashed")
    c.label((M, 0), "a", pos="below left", size="footnotesize")
    c.label((0, M), "b", pos="below left", size="footnotesize")
    for c0, col, w in LEVELS:
        for sign in (1, -1):
            c.path(branch(c0, sign), color=col, width=w)
    c.label((1.6, 1 / 1.6), r"ab = 1", pos="above right", size="scriptsize", color="series1")
    c.label((2.2, 2 / 2.2), r"ab = 2", pos="above right", size="scriptsize", color="series3")
    c.label((-1.6, 1 / 1.6), r"ab = -1", pos="above left", size="scriptsize", color="series2")
    c.point((2, 1), color="ink", r=2.0)
    c.point((1, 2), color="ink", r=2.0)
