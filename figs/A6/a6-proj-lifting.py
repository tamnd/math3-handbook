"""A6, Chapter 3, fig:proj-lifting. The lift through p: Z^3 -> Z^2 of a map f from the free module P = Z^2.

p(a, b, c) = (a + c, b + c) is onto, and f: Z^2 -> Z^2 has the matrix with columns f(e1) = (2, 1) and
f(e2) = (1, 1). A lift g only has to send each basis vector of P to a preimage of its image: g(e1) = (1, 0, 1) and
g(e2) = (0, 0, 1). The program checks that p is onto (p(1,0,0) = e1, p(0,1,0) = e2), that p g = f as matrices, that
the kernel of p is spanned by (1, 1, -1), and that adding a multiple of (1, 1, -1) to a column of g gives a second
lift, so the lift is not unique.
"""

import numpy as np

from mhb.figlib import FULL, figure

PM = np.array([[1, 0, 1], [0, 1, 1]])            # p: Z^3 -> Z^2
F = np.array([[2, 1], [1, 1]])                   # f: Z^2 -> Z^2, columns f(e1), f(e2)
G = np.array([[1, 0], [0, 0], [1, 1]])           # g: Z^2 -> Z^3, columns g(e1), g(e2)
K = np.array([1, 1, -1])                         # spans ker p
assert (PM @ np.array([1, 0, 0]) == [1, 0]).all() and (PM @ np.array([0, 1, 0]) == [0, 1]).all()
assert (PM @ G == F).all()
assert (PM @ K == 0).all() and np.linalg.matrix_rank(PM) == 2      # ker p has rank 3 - 2 = 1, and K is primitive
G2 = G + np.outer(K, [0, 1])
assert (PM @ G2 == F).all() and not (G2 == G).all()

ALT = ("A triangle of free modules. P equals Z squared at the top right, Z cubed at the lower left and Z squared at "
       "the lower right. The bottom arrow p has the matrix with rows 1, 0, 1 and 0, 1, 1. The downward arrow f has "
       "the matrix with rows 2, 1 and 1, 1. The dashed lift g, in the accent colour, has the matrix with rows 1, 0; "
       "0, 0; 1, 1. To the right, the two choices: e1 goes to (1, 0, 1), which p sends to (2, 1), the image f(e1); "
       "e2 goes to (0, 0, 1), which p sends to (1, 1), the image f(e2).")


def mat(rows):
    body = r" \\ ".join(" & ".join(str(x) for x in r) for r in rows)
    return r"\left(\begin{smallmatrix}" + body + r"\end{smallmatrix}\right)"


@figure("a6-proj-lifting", size=(FULL, 1.8), alt=ALT)
def lifting(c):
    top, lo, ro = (3.4, 2.4), (0.0, 0.0), (3.4, 0.0)
    c.label(top, r"P = \mathbb{Z}^2", pos="center")
    c.label(lo, r"\mathbb{Z}^3", pos="center")
    c.label(ro, r"\mathbb{Z}^2", pos="center")
    c.label((4.9, 0.0), "0", pos="center")
    c.arrow((0.4, 0.0), (3.0, 0.0), width=0.7)
    c.label((1.7, -0.15), "p = " + mat(PM), pos="below", box=(1.7, 0.6))
    c.arrow((3.8, 0.0), (4.7, 0.0), width=0.7)
    c.arrow((3.4, 2.1), (3.4, 0.3), width=0.7)
    c.label((3.55, 1.2), "f = " + mat(F), pos="right", box=(1.4, 0.6))
    c.arrow((2.85, 2.2), (0.3, 0.3), color="accent", width=0.9, dash="dashed")
    c.label((1.45, 1.35), "g = " + mat(G), pos="above left", color="accent", box=(1.4, 0.85))
    x0 = 6.6
    for y, e, ge, fe in ((1.9, "e_1", G[:, 0], F[:, 0]), (0.9, "e_2", G[:, 1], F[:, 1])):
        c.label((x0, y), e, pos="center")
        c.arrow((x0 + 0.3, y), (x0 + 1.1, y), color="accent", width=0.7, label="g", pos="above", at=0.5)
        c.label((x0 + 1.9, y), "(" + ", ".join(map(str, ge)) + ")", pos="center", color="accent")
        c.arrow((x0 + 2.7, y), (x0 + 3.5, y), width=0.7, label="p", pos="above", at=0.5)
        c.label((x0 + 4.1, y), "(" + ", ".join(map(str, fe)) + ")", pos="center")
        c.label((x0 + 4.6, y), "= f(" + e + ")", pos="right")
    c.label((x0 + 2.6, 0.0), r"\ker p = \mathbb{Z}\,(1, 1, -1)", pos="center", color="muted", size="footnotesize")
