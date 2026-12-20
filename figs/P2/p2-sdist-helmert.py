"""P2, Chapter 2, fig:sdist-helmert (03-sdist-orthogonal.md). The mean as a projection.

The method: x = (1, 2, 6), its projection (3, 3, 3) on the line of 1 = (1, 1, 1), and the residual (-2, -1, 3),
which lies in the plane x_1 + x_2 + x_3 = 0, drawn as a disc of radius 4 around the origin. The program checks the
orthogonality of the residual to 1 and the squared lengths 41 = 27 + 14.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X = np.array([1.0, 2.0, 6.0])
ONE = np.ones(3)
P = X.mean() * ONE
E = X - P
assert np.allclose(P, 3) and np.allclose(E, (-2, -1, 3)) and abs(E @ ONE) < 1e-12
assert X @ X == 41 and P @ P == 27 and E @ E == 14
U1 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2)
U2 = np.array([1.0, 1.0, -2.0]) / math.sqrt(6)
DISC = [tuple(4 * (math.cos(t) * U1 + math.sin(t) * U2)) for t in np.linspace(0, 2 * math.pi, 73)[:-1]]
ALT = ("A three-dimensional picture. From the origin, an arrow to the data point x = (1, 2, 6), an arrow along the "
       "diagonal line of the vector of ones to (3, 3, 3), and the residual arrow from (3, 3, 3) to x, at a right "
       "angle to the diagonal. A light disc through the origin is the plane of vectors with sum 0; a copy of the "
       "residual from the origin lies in it.")


@figure("p2-sdist-helmert", size=(WIDE, 3.0), view=(-25, 28), alt=ALT)
def helmert(c):
    c.polygon3(DISC, fill="series3", k=0.88, edge="muted")
    c.axes3(length=6.5, labels=("x_1", "x_2", "x_3"))
    c.segment3((0, 0, 0), tuple(5.2 * ONE), color="muted", width=0.5, dash="dashed")
    c.segment3((0, 0, 0), tuple(E), color="series2", width=0.8, arrow=True)
    c.segment3((0, 0, 0), tuple(P), color="series1", width=1.2, arrow=True)
    c.segment3(tuple(P), tuple(X), color="series2", width=1.2, arrow=True)
    c.segment3((0, 0, 0), tuple(X), color="ink", width=0.8, arrow=True)
    c.point(tuple(X), r"\mathbf{x}", pos="above")
    c.point(tuple(P), r"\overline{x}\mathbf{1}", pos="right", color="series1")
    c.label(tuple(E), r"\mathbf{x} - \overline{x}\mathbf{1}", pos="right", color="series2", size="footnotesize")
    c.label(tuple(5.2 * ONE), r"\mathbf{1}", pos="right", color="muted")
