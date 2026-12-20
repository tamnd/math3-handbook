"""A6, Chapter 14, fig:mrt-theorem. The two functors of the Morita theorem for a progenerator P.

Two dots, R-Mod on the left and S-Mod on the right, with S = End_R(P)^op. An upper arrow Hom_R(P, -) goes right and a
lower arrow P (x)_S - goes left. Under them: P goes to S, and S goes back to P; mu and nu are isomorphisms there first.
The program checks the case R = M_2(Q), P = R E_11 (the first column), where S = E_11 R E_11 is Q. It computes, as
spaces over Q, Hom_R(P, R) = E_11 R of dimension 2, End_R(P) = E_11 R E_11 of dimension 1, and checks that P^2 has the
dimension 4 of R and that P E_11 + P E_12 = R, the image of P^2 -> R, (x, y) -> x E_11 + y E_12, so that P is a
generator.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j):
    e = np.zeros((2, 2))
    e[i, j] = 1
    return e


BASIS = [unit(i, j) for i in range(2) for j in range(2)]
E11 = unit(0, 0)


def dim(mats):
    return np.linalg.matrix_rank(np.array([m.ravel() for m in mats]))


P = [a @ E11 for a in BASIS]                       # R E_11, the first column
assert dim(P) == 2
assert dim([E11 @ a for a in BASIS]) == 2          # Hom_R(P, R) = E_11 R
assert dim([E11 @ a @ E11 for a in BASIS]) == 1    # End_R(P) = E_11 R E_11, so S = Q
assert dim([p @ b for p in P for b in BASIS]) == 4 # P R = R: the image of P^2 -> R, (x, y) -> x E_11 + y E_12
assert 2 * dim(P) == dim(BASIS)

ALT = ("Two dots, R-Mod on the left and S-Mod on the right. An upper arrow from left to right is marked Hom R of P, "
       "and a lower arrow from right to left is marked P tensor over S. Under the left dot stands P, under the right "
       "dot S, with a dashed arrow from P to S and one from S back to P, and the note that mu and nu are "
       "isomorphisms.")


@figure("a6-mrt-theorem", size=(FULL, 1.7), alt=ALT)
def theorem(c):
    a, b = (0.0, 0.8), (4.0, 0.8)
    c.point(a, r"R\text{-}\mathrm{Mod}", pos="left")
    c.point(b, r"S\text{-}\mathrm{Mod}", pos="right", color="accent")
    c.arrow((0.2, 0.95), (3.8, 0.95), label=r"H = \operatorname{Hom}_R(P, -)", pos="above", at=0.5)
    c.arrow((3.8, 0.65), (0.2, 0.65), color="accent", label=r"T = P \otimes_S -", pos="below", at=0.5)
    c.label((0.0, -0.1), "P", pos="center")
    c.label((4.0, -0.1), "S", pos="center", color="accent")
    c.arrow((0.3, -0.05), (3.7, -0.05), color="muted", width=0.5, dash="dashed")
    c.arrow((3.7, -0.25), (0.3, -0.25), color="muted", width=0.5, dash="dashed")
    c.label((2.0, -0.6), r"\mu_P \colon TH(P) \cong P, \quad \nu_S \colon S \cong HT(S)", pos="center", size="footnotesize", color="muted")
