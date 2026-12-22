"""G8, Chapter 4, fig:rcur-berger.

The Berger spheres: S^3 with the fibres of the Hopf map scaled by e. (a) The sectional curvatures e^2 of the planes with the
fibre direction and 4 - 3e^2 of the horizontal plane, for 0 < e <= 1.15. (b) The scalar curvature 2 (4 - 3e^2) + 4 e^2 = 8 - 2e^2 and
the volume 2 pi^2 e.

The program computes the three curvatures from the brackets of the orthonormal frame, [e1, e2] = 2e e3, [e2, e3] = (2/e) e1,
[e3, e1] = (2/e) e2, with the general formula of Koszul for a left-invariant frame. It checks the formulas, and the scalar
curvatures 7.875, 7.5, 6.875 and 6 for e = 0.25, 0.5, 0.75 and 1.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def curvatures(e):
    """The matrix of the numbers K(e_i, e_j) of the Berger sphere, from the structure constants c[i][j][k]."""
    c = np.zeros((3, 3, 3))
    for (i, j, k), v in (((0, 1, 2), 2 * e), ((1, 2, 0), 2 / e), ((2, 0, 1), 2 / e)):
        c[i, j, k], c[j, i, k] = v, -v
    # g[i, j, k] = <nabla_{e_i} e_j, e_k>
    g = np.array([[[(c[i, j, k] - c[j, k, i] + c[k, i, j]) / 2 for k in range(3)] for j in range(3)] for i in range(3)])
    R = (np.einsum("jkm,iml->ijkl", g, g) - np.einsum("ikm,jml->ijkl", g, g) - np.einsum("ijm,mkl->ijkl", c, g))
    return np.array([[R[i, j, j, i] for j in range(3)] for i in range(3)])


SCAL = {0.25: 7.875, 0.5: 7.5, 0.75: 6.875, 1.0: 6.0}
for e in (0.25, 0.5, 0.75, 1.0, 1.1):
    k = curvatures(e)
    assert abs(k[0, 1] - 4 + 3 * e * e) < 1e-12 and abs(k[0, 2] - e * e) < 1e-12 and abs(k[1, 2] - e * e) < 1e-12
    assert abs(k.sum() - 8 + 2 * e * e) < 1e-12 and abs(k.sum() - SCAL.get(e, k.sum())) < 1e-12
ALT = ("Two panels. On the left a band between a rising parabola from 0 and a falling parabola from 4. They meet at the "
       "value 1 for e = 1. On the right a curve that falls from 8 to 6 with four dots on it, and a line from 0 that rises to "
       "19.7 at e = 1.")


@figure("g8-rcur-berger", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def berger(a, b):
    tx = [(0.5, "0.5"), (1, "1")]
    p = Plot(a, (0, 1.2), (0, 4.3), xlabel=r"\varepsilon", ylabel="K", xticks=tx, yticks=[(1, "1"), (4, "4")])
    es = np.linspace(0, 1.15, 60)
    a.path([p.at((e, e * e)) for e in es] + [p.at((e, 4 - 3 * e * e)) for e in es[::-1]], color=None, closed=True,
           fill=tint("accent", 0.85))
    p.f(lambda e: e * e, 0, 1.15, color="ink", width=1.2)
    p.f(lambda e: 4 - 3 * e * e, 0, 1.15, color="accent", width=1.2)
    p.path([(1, 0), (1, 1)], color="muted", width=0.6, dash="dashed")
    p.label((0.62, 4 - 3 * 0.62 ** 2), r"4 - 3\varepsilon^2", pos="above right")
    p.label((0.5, 0.25), r"\varepsilon^2", pos="above left", gap=2)
    q = Plot(b, (0, 1.2), (0, 23), xlabel=r"\varepsilon", xticks=tx, yticks=[(8, "8"), (16, "16")])
    q.f(lambda e: 8 - 2 * e * e, 0, 1.15, color="accent", width=1.2)
    q.f(lambda e: 2 * math.pi ** 2 * e, 0, 1.15, color="ink", width=1.2)
    for e, s in SCAL.items():
        q.dot((e, s), color="accent", r=1.7)
    q.label((0.83, 8 - 2 * 0.83 ** 2), r"\operatorname{scal} = 8 - 2\varepsilon^2", pos="below", gap=4)
    q.label((0.7, 2 * math.pi ** 2 * 0.7), r"2\pi^2 \varepsilon", pos="above left")
