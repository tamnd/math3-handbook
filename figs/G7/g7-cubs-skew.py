"""G7, Chapter 11, fig:cubs-skew. Two skew lines l and m of a cubic surface, their transversals and the third point p.

The surface is the diagonal surface of Clebsch, x_i = Re(z e^(i t)) + Re(u e^(2 i t)) with t = 72 degrees, and l is u = 0,
m is z = 0. A real projective map puts l at height 1 in the direction of X and m at height -1 in the direction of Y. The
program checks that all drawn lines lie on the surface and that the dashed line meets it in p.
"""

import numpy as np

from mhb.figlib import figure

K = np.radians(72) * np.arange(5)
SCALE = 0.5


def F(v):
    a, b, c, d = v
    return ((a * np.cos(K) - b * np.sin(K) + c * np.cos(2 * K) - d * np.sin(2 * K)) ** 3).sum()


def place(v):
    a, b, c, d = v
    return np.array([-SCALE * a, -SCALE * c, b - d]) / (b + d)


def two(alpha, beta):
    """The point of l with the angle alpha and the point of m with the angle beta, with positive last coordinates."""
    a, b = np.radians([alpha, beta])
    p, q = np.array([np.cos(a), np.sin(a), 0, 0]), np.array([0, 0, np.cos(b), np.sin(b)])
    return p * np.sign(p[1]), q * np.sign(q[3])


ENDS = []
for i in range(5):
    p, q = two(18 + 36 * i, 72 * i - 54)
    assert all(abs(F(s * p + t * q)) < 1e-9 for s, t in ((1, 0), (0, 1), (1, 1), (1, -2)))
    ENDS.append((place(p), place(q)))
P, Q = two(33, 41)
g = np.array([F(P + Q), F(P - Q)])                                  # F(s P + t Q) = s t (s P' + t R')
p1, r1 = (g[0] - g[1]) / 2, (g[0] + g[1]) / 2
assert p1 * r1 < 0                                                  # so p is between the two lines
X = abs(r1) * P + abs(p1) * Q
assert abs(F(X)) < 1e-9
PX = place(X)
assert -0.6 < PX[2] < 0.6

ALT = ("A horizontal line l above and a horizontal line m below in another direction. Five lines join l and m. A dashed "
       "line from a point of l to a point of m has a marked point p in between.")
W = 1.85


@figure("g7-cubs-skew", size=(4.4, 3.2), view=(-62, 24), alt=ALT)
def skew(cv):
    for i, (a, b) in enumerate(ENDS):
        d = 0.16 * (b - a) / np.linalg.norm(b - a)
        cv.segment3(a - d, b + d, color="series2", width=1.3)
        cv.label(b + 1.2 * d, f"n_{i + 1}", pos="below")
    cv.segment3((-W, 0, 1), (W, 0, 1), color="series1", width=2.0)
    cv.segment3((0, -W, -1), (0, W, -1), color="series1", width=2.0)
    cv.segment3(place(P), place(Q), color="ink", width=1.0, dash="dashed")
    for v in (place(P), place(Q)):
        cv.point(v, color="ink", r=2.0)
    cv.point(PX, "p", pos="right", color="ink", r=2.4)
    cv.label((W, 0, 1), "l", pos="right")
    cv.label((0, W, -1), "m", pos="right")
