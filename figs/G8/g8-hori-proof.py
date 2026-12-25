"""G8, Chapter 6, fig:hori-proof.

A sketch of the two steps in the proof of the theorem of Hopf and Rinow, in the plane. (a) The circle of radius 0.7
around p, the point p' of the circle that is nearest to q, the geodesic through it, and another curve from p to q that
meets the circle at a point farther from q. (b) The point x of the geodesic from p, the circle of radius 0.6 around x
and a point x' on it beside the geodesic. The path from p over x to x' has a corner at x.

The program checks the distances from the centres and that p' is the nearest point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, Q, R = np.array([0.0, 0.0]), np.array([3.1, 0.9]), 0.7
P1 = P + R * (Q - P) / np.linalg.norm(Q - P)
ring = [P + R * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 721)]
assert abs(min(math.dist(z, Q) for z in ring) - math.dist(P1, Q)) < 1e-4
A0 = math.radians(75)
X0 = P + R * np.array([math.cos(A0), math.sin(A0)])


def other(t):
    """A cubic curve of Bezier from p to q that starts in the direction of X0."""
    c = (P, P + 2.2 * X0, Q + np.array([-0.9, 1.0]), Q)
    b = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)
    return sum(w * z for w, z in zip(b, c))


CURVE = np.array([other(t) for t in np.linspace(0, 1, 81)])
hit = next(z for z in CURVE if np.linalg.norm(z - P) >= R)
assert math.dist(hit, Q) > math.dist(P1, Q) + 0.2
X = np.array([1.5, 0.0])
S = 0.6
X1 = X + S * np.array([math.cos(math.radians(38)), math.sin(math.radians(38))])
Q2 = X + 2.7 * (X1 - X) / S * 0.75
assert abs(math.dist(X, X1) - S) < 1e-12
ALT = ("On the left a point p with a small circle, a straight line from p through the point p prime of the circle to q, "
       "and a longer curve from p to q. On the right a line from p to x, a small circle around x, and a point x prime "
       "on the circle that does not lie on the line, so that the path turns at x.")


@figure("g8-hori-proof", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def picture(a, b):
    a.circle(P, R, color="muted", width=0.8)
    a.path(CURVE, color="muted", width=0.9, dash="dashed")
    a.path([P, Q], color="series1", width=1.3)
    a.point(P, "p", pos="below left")
    a.point(P1, "p'", pos="below right", color="series1")
    a.point(Q, "q", pos="right")
    a.point(hit, r=1.3)
    a.label((P1 + Q) / 2, r"\gamma", pos="below", color="series1")
    b.circle(X, S, color="muted", width=0.8)
    b.path([(0, 0), X], color="series1", width=1.3)
    b.path([X, X + np.array([1.5, 0])], color="series1", width=0.9, dash="dashed")
    b.path([X, X1], color="series2", width=1.3)
    b.path([X1, Q2], color="muted", width=0.8, dash="dashed")
    b.point((0, 0), "p", pos="below")
    b.point(X, "x", pos="below")
    b.point(X1, color="series2")
    b.label(X1 + np.array([0.09, 0.02]), "x'", pos="below right", color="series2")
    b.point(Q2, "q", pos="right")
    b.label((0.6, 0), r"\gamma", pos="above", color="series1")
