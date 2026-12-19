"""N2, Chapter 9, fig:lag-distance.

The points of the parabola y = x^2 closest to p = (0, 2) are (+-sqrt(3/2), 3/2), at the distance sqrt 7 / 2 = 1.323.
The circle of that radius around p touches the parabola there, and the segments from p to the two points are normal
to the parabola. The third solution of the equations of Lagrange, the origin, is at the distance 2; near it the
parabola runs inside the dashed circle of radius 2, so the origin is a local maximum of the distance on the curve.

The method: the program checks the three solutions of (2x, 2(y - 2)) = lambda (-2x, 1) with y = x^2, the smallest
distance over 4001 points of the parabola, and that the distance at x = +-0.3 is less than 2.
"""

import math

import numpy as np

from mhb.figlib import figure

P = np.array([0.0, 2.0])
X0 = math.sqrt(1.5)
Q1, Q2 = np.array([X0, 1.5]), np.array([-X0, 1.5])
D = math.sqrt(7) / 2


def dist(x):
    return math.hypot(x, x * x - 2)


for q, lam in [(Q1, -1.0), (Q2, -1.0), (np.zeros(2), -4.0)]:
    x, y = q
    assert abs(y - x * x) < 1e-12
    assert np.allclose([2 * x, 2 * (y - 2)], [lam * -2 * x, lam * 1])
xs = np.linspace(-2, 2, 4001)
assert abs(min(dist(x) for x in xs) - D) < 1e-6 and abs(dist(X0) - D) < 1e-12
assert dist(0.3) < 2 and dist(-0.3) < 2 and dist(0) == 2
PAR = [(x, x * x) for x in np.linspace(-1.85, 1.85, 200)]
ALT = ("Axes x and y. An upward parabola y = x^2 and the point p = (0, 2) above its vertex. A circle around p of "
       "radius 1.32 touches the parabola at two points (1.22, 1.5) and (-1.22, 1.5), which are joined to p by "
       "segments. A larger dashed circle around p of radius 2 passes through the origin, and near the origin the "
       "parabola lies inside it.")


@figure("n2-distance-to-curve", size=(3.0, 2.6), alt=ALT)
def distance(c):
    c.view(-2.2, 2.2, -0.3, 4.1)
    c.arrow((-2.2, 0), (2.2, 0), color="muted", width=0.5)
    c.arrow((0, -0.3), (0, 4.1), color="muted", width=0.5)
    c.label((2.2, 0), "x", pos="above left")
    c.label((0, 4.1), "y", pos="left")
    c.circle(P, 2.0, color="muted", width=0.6, dash="dashed")
    c.circle(P, D, color="accent", width=0.9)
    c.path(PAR, color="ink", width=1.2)
    for q in (Q1, Q2):
        c.segment(P, q, color="accent", width=0.8)
        c.point(q, color="accent")
    c.point(P, r"\mathbf{p}", pos="above")
    c.point((0, 0), color="ink", hollow=True)
    c.label(Q1, r"(\sqrt{3/2}, \tfrac32)", pos="right", size="small", halo=True, gap=4.5)
    c.label((1.85, 1.85 ** 2), "y = x^2", pos="right", size="small")
