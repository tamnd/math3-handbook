"""N10, Chapter 2, fig:hgr-adapted-norm. The Euclidean and an adapted unit ball for a matrix with a Jordan block.

A has the rows (0.5, 1) and (0, 0.5), with the double eigenvalue 0.5. In the Euclidean norm A is not a contraction:
|A e2| = |(1, 0.5)| > 1, and the image of the unit disc is an ellipse that leaves the disc. In the norm
max(|x|/4, |y|) the image of the unit ball, the rectangle |x| <= 4, |y| <= 1, is a parallelogram inside the
rectangle shrunk by 0.75. The program checks the operator norms: the Euclidean one is the largest singular value,
and the adapted one, over the corners of the rectangle, is 0.75.
"""

import math

import numpy as np

from n10tick import halo_ticks

from mhb.figlib import FULL, figure, style

A = np.array([[0.5, 1.0], [0.0, 0.5]])
S = np.linalg.svd(A, compute_uv=False)
assert S[0] > 1.2 and abs(S[0] - 1.2071) < 1e-4
assert all(abs(v - 0.5) < 1e-12 for v in np.linalg.eigvals(A))


def adapted(p):
    return max(abs(p[0]) / 4, abs(p[1]))


RECT = [(4, 1), (-4, 1), (-4, -1), (4, -1)]
IMG = [tuple(A @ np.array(p)) for p in RECT]
assert abs(max(adapted(q) for q in IMG) - 0.75) < 1e-12
CIRC = [(math.cos(2 * math.pi * k / 200), math.sin(2 * math.pi * k / 200)) for k in range(201)]
ELL = [tuple(A @ np.array(p)) for p in CIRC]
assert max(math.hypot(*q) for q in ELL) > 1.2

ALT = ("Two panels. Left: the unit circle in grey and its image under A, a thin tilted ellipse in accent whose ends "
       "stick out of the circle. Right: a wide grey rectangle from -4 to 4 across and -1 to 1 up, a dashed "
       "rectangle three quarters of its size, and the image of the big rectangle, an accent parallelogram that "
       "lies inside the dashed one and touches its left and right sides.")


@figure("n10-hgr-adapted-norm", size=(FULL, 1.9), panels=2, share=False, ratios=(1, 2.3), alt=ALT)
def adapted_norm(a, b):
    a.axes(-1.3, 1.3, -1.3, 1.3, xticks=[-1, 1], yticks=[-1, 1], zero="")
    a.path(CIRC, color="muted", width=style.VECTOR)
    a.path(ELL, color="accent", width=style.CURVE, closed=True)
    halo_ticks(a, moves={"-1": "below left", "1": "above right"})
    a.caption = "Euclidean norm"
    b.axes(-4.6, 4.6, -1.3, 1.3, xticks=[-4, -3, 3, 4], yticks=[-1, 1], zero="")
    b.path(RECT, color="muted", width=style.VECTOR, closed=True)
    b.path([(3, 0.75), (-3, 0.75), (-3, -0.75), (3, -0.75)], color="muted", width=style.CTRL, dash="dashed",
           closed=True)
    b.path(IMG, color="accent", width=style.CURVE, closed=True)
    halo_ticks(b, moves={"-4": "below left", "4": "below right", "-3": "above left", "3": "above right"})
    b.caption = r"the norm $\max(|x|/4, |y|)$"
