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
P, Q = two(41, 29)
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


def behind(cam, s, t):
    """Is the segment s behind the segment t at their crossing on the page?"""
    (a, b), (c, d) = s, t
    A, B, C, D = (np.asarray(cam.project(v)) for v in (a, b, c, d))
    if abs(np.linalg.det([B - A, D - C])) < 1e-9:
        return False
    x, y = np.linalg.solve(np.column_stack([B - A, C - D]), C - A)
    return 0 < x < 1 and 0 < y < 1 and (a + x * (b - a) - c - y * (d - c)) @ cam.eye < 0


@figure("g7-cubs-skew", size=(4.4, 3.2), view=(-62, 24), alt=ALT)
def skew(cv):
    at, segs = cv.camera.project, []
    for a, b in ENDS + [(place(P), place(Q))]:
        d = 0.16 * (b - a) / np.linalg.norm(b - a) * (len(segs) < 5)
        segs.append((a - d, b + d))
    left = list(range(6))
    while left:                                                     # from the back to the front, with a gap at each crossing
        i = next(i for i in left if not any(behind(cv.camera, segs[j], segs[i]) for j in left if j != i))
        left.remove(i)
        a, b = segs[i]
        cv.segment(at(a + 0.2 * (b - a)), at(b - 0.13 * (b - a)), color="white", width=3.6)
        cv.segment(at(a), at(b), color="ink" if i == 5 else "series2", width=1.0 if i == 5 else 1.3,
                   dash="dashed" if i == 5 else "solid")
    for i in range(5):
        cv.label(at(segs[i][1]), f"n_{i + 1}", pos="below")
    for a, b, n in (((-W, 0, 1), (W, 0, 1), "l"), ((0, -W, -1), (0, W, -1), "m")):
        cv.segment(at(a), at(b), color="series1", width=2.0)
        cv.label(at(b), n, pos="right")
    for v in (place(P), place(Q)):
        cv.point(at(v), color="ink", r=2.0)
    cv.point(at(PX), "p", pos="right", color="ink", r=2.4)
