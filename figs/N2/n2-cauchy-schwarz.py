"""N2, Chapter 1, fig:rn-cauchy-schwarz.

The projection p of y on the line of x: p and y - p meet at a right angle, so |p| <= |y|, and |p| = |x . y| / |x|.

The method: the program computes p = (x . y / x . x) x, checks (y - p) . x = 0, |p| = |x . y| / |x| and |p| < |y|.
"""

import math

import numpy as np

from mhb.figlib import figure

X = np.array([3.0, 1.0])
Y = np.array([1.4, 2.4])
P = (X @ Y) / (X @ X) * X
assert abs((Y - P) @ X) < 1e-12
assert abs(np.linalg.norm(P) - abs(X @ Y) / np.linalg.norm(X)) < 1e-12
assert np.linalg.norm(P) < np.linalg.norm(Y)
ALT = ("A dashed line through the origin O in the direction of an arrow x. A second arrow y leaves O above the line. "
       "From the tip of y a segment drops at a right angle to the line, and meets it at the tip of the vector p, "
       "drawn thick along the line. The segment from p to y is labelled y - p.")


@figure("n2-cauchy-schwarz", size=(3.3, 1.7), alt=ALT)
def projection(c):
    c.segment(-0.25 * X, 1.35 * X, color="muted", width=0.4, dash="dashed")
    c.arrow((0, 0), X, label=r"\mathbf{x}", pos="below right")
    c.arrow((0, 0), Y, label=r"\mathbf{y}", pos="above left")
    c.arrow((0, 0), P, color="accent", width=1.6, label=r"\mathbf{p}", pos="below", at=0.55)
    c.segment(P, Y, color="accent", width=0.8, dash="dashed")
    c.label((P + Y) / 2, r"\mathbf{y} - \mathbf{p}", pos="right", color="accent")
    c.right_angle(P, Y, (0, 0))
    c.point((0, 0), "O", pos="below left")
    assert math.isclose(P[1] / P[0], X[1] / X[0])
