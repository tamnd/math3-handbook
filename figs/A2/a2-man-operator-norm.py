"""A2, Chapter 13, fig:man-operator-norm. The operator norm is the largest stretch of the unit ball.

A = [[1.5, 0.5], [0.3, 1]]. Panel (a): the unit circle and its image, an ellipse whose longest radius is the spectral
norm sigma_1 = 1.726 (the dashed circle). Panel (b): the unit square of the max norm and its image, a parallelogram
that touches the square of half side |A|_inf = 2, the largest row sum, at A(1, 1) = (2, 1.3). The program checks both
numbers.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

A = np.array([[1.5, 0.5], [0.3, 1.0]])
U, S, VT = np.linalg.svd(A)
SIG1 = S[0]
assert abs(SIG1 - 1.7257) < 1e-4
NINF = np.abs(A).sum(axis=1).max()
assert NINF == 2.0 and np.allclose(A @ [1, 1], [2.0, 1.3])
T = np.linspace(0, 2 * math.pi, 241)
CIRCLE = np.array([[math.cos(t), math.sin(t)] for t in T])
ELLIPSE = CIRCLE @ A.T
assert abs(np.linalg.norm(ELLIPSE, axis=1).max() - SIG1) < 1e-3
V1 = VT[0] if VT[0][0] > 0 else -VT[0]
SQUARE = np.array([(1, 1), (-1, 1), (-1, -1), (1, -1)], dtype=float)

ALT = ("Two panels. Left: the unit circle and a tilted ellipse, its image under A. A dashed circle of radius 1.73 "
       "touches the ellipse at the ends of its long axis, and an arrow from the origin to that point is marked A v. "
       "Right: the square with corners (plus or minus 1, plus or minus 1), its image, a parallelogram, and a dashed "
       "square of half side 2 that the parallelogram touches at the point (2, 1.3).")


@figure("a2-man-operator-norm", size=(FULL, 2.4), panels=2, alt=ALT)
def operator_norm(a, b):
    for c in (a, b):
        c.segment((-2.3, 0), (2.3, 0), color="muted", width=style.AXIS)
        c.segment((0, -2.3), (0, 2.3), color="muted", width=style.AXIS)
    a.polygon(ELLIPSE, fill=tint("accent", 0.85), color="accent", width=style.CONSTR)
    a.polygon(CIRCLE, color="ink", width=style.CONSTR)
    a.circle((0, 0), SIG1, color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((0, 0), V1, label="v", pos="above left", at=0.6)
    a.arrow((0, 0), A @ V1, color="accent", label="Av", pos="above right")
    a.label((-1.25, -1.25), r"\lVert A \rVert_2 = 1.73", pos="below left", size="footnotesize")
    b.polygon(SQUARE @ A.T, fill=tint("accent", 0.85), color="accent", width=style.CONSTR)
    b.polygon(SQUARE, color="ink", width=style.CONSTR)
    b.polygon(SQUARE * NINF, color="muted", width=style.CONSTR, dash="dashed")
    b.point(A @ [1, 1], label="A(1,1)", pos="above left", color="accent")
    b.label((-NINF, -NINF), r"\lVert A \rVert_\infty = 2", pos="above right", size="footnotesize", gap=4)
    a.caption = r"the 2-norm"
    b.caption = r"the max norm"
