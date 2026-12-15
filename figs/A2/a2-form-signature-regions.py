"""A2, Chapter 10, fig:form-signature-regions. The signature of a x^2 + 2xy + c y^2 in the (a, c) plane.

The matrix [[a, 1], [1, c]] has determinant ac - 1 and trace a + c. When ac > 1 both eigenvalues have the sign of
a: the signature is (2, 0) for a > 0 and (0, 2) for a < 0. When ac < 1 it is (1, 1). On the hyperbola ac = 1 one
eigenvalue is 0. The method: the program checks the signature from numpy's eigenvalues at a grid of points
against this rule, then fills the two regions ac > 1 bounded by the branches of the hyperbola.
"""

import numpy as np

from mhb.figlib import HALF, figure, style


def sig(a, c):
    ev = np.linalg.eigvalsh(np.array([[a, 1.0], [1.0, c]]))
    return int((ev > 1e-9).sum()), int((ev < -1e-9).sum())


def rule(a, c):
    if a * c > 1:
        return (2, 0) if a > 0 else (0, 2)
    return (1, 1)


for a in np.linspace(-3.1, 3.1, 25):
    for c in np.linspace(-3.1, 3.1, 25):
        if abs(a * c - 1) > 1e-6:
            assert sig(a, c) == rule(a, c), (a, c)
assert sig(1, 1) == (1, 0) and sig(-1, -1) == (0, 1)

R = 3.0
t = np.linspace(1 / R, R, 120)
branch = list(zip(t, 1 / t))

ALT = ("Axes a and c from -3 to 3, and the hyperbola a c = 1 in black, with one branch in the upper right quadrant "
       "and one in the lower left. The region beyond the upper right branch is coloured and labelled (2, 0). The "
       "region beyond the lower left branch is dark grey and labelled (0, 2). The rest, labelled (1, 1), is white.")


@figure("a2-form-signature-regions", size=(HALF + 0.6, 2.8), alt=ALT)
def regions(cv):
    cv.region(branch + [(R, R)], color="accent", k=0.7)
    cv.region([(-x, -y) for x, y in branch] + [(-R, -R)], color="ink", k=0.6)
    cv.axes(-R, R, -R, R, xlabel="a", ylabel="c", xticks=[-2, 2], yticks=[-2, 2], zero="")
    cv.curve(branch, color="ink", width=style.CURVE)
    cv.curve([(-x, -y) for x, y in branch], color="ink", width=style.CURVE)
    cv.label((2.15, 2.15), "(2, 0)", pos="center")
    cv.label((-2.15, -2.15), "(0, 2)", color="white", pos="center")
    cv.label((-1.6, 1.6), "(1, 1)", pos="center")
    cv.label((1.6, -1.6), "(1, 1)", pos="center")
