"""A1, Chapter 8, fig:charpoly-graph. The characteristic polynomial of B = [[2, 1, 0], [1, 3, 1], [0, 1, 2]].

The graph of p_B(t) = t^3 - 7 t^2 + 14 t - 8 for t in [-0.3, 4.6], with its roots 1, 2, 4 (the eigenvalues) in the
accent and the value p_B(0) = -det B = -8 on the vertical axis. The method: the program computes the coefficients
from B (trace, sum of principal 2 by 2 minors, determinant) and asserts them and the roots.
"""

import numpy as np

from mhb.figlib import figure, style

B = np.array([[2.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]])
TR = np.trace(B)
M2 = sum(np.linalg.det(B[np.ix_(ij, ij)]) for ij in ([0, 1], [0, 2], [1, 2]))
DET = np.linalg.det(B)
assert np.isclose(TR, 7) and np.isclose(M2, 14) and np.isclose(DET, 8)
ROOTS = (1.0, 2.0, 4.0)
assert np.allclose(sorted(np.linalg.eigvalsh(B)), ROOTS)


def p(t):
    return t ** 3 - 7 * t ** 2 + 14 * t - 8


assert all(abs(p(r)) < 1e-12 for r in ROOTS) and p(0) == -8
ALT = ("The graph of a cubic polynomial. It rises from below, crosses the horizontal axis at 1, turns down, crosses "
       "at 2, turns up and crosses at 4. It meets the vertical axis at -8.")


@figure("a1-charpoly-graph", size=(3.6, 2.5), aspect="auto", alt=ALT)
def charpoly(c):
    c.axes(-0.3, 4.6, -9, 6, xlabel=r"\lambda", ylabel=r"p_B(\lambda)", xticks=[1, 2, 3, 4], yticks=[-8, -4, 4],
           grid=False)
    c.function(p, -0.06, 4.6, n=200, color="accent", width=style.CURVE)
    for r in ROOTS:
        c.point((r, 0), color="accent", r=1.9)
    c.point((0, -8), color="ink", r=1.6)
    c.label((0, -8), r"-\det B", pos="right", size="footnotesize")
