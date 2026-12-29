"""G26, Chapter 2, fig:cbod-sum. A square plus a disc, and a triangle plus its reflection.

Left: Q = [0, 1]^2 and the sum Q + rB with r = 0.3. Its boundary is four sides of Q pushed out by r and four quarter
circles. The program checks that its area is 1 + 4r + pi r^2. Right: T = conv{0, e1, e2}, -T and the sum T - T. The
program forms T - T as the hull of the nine differences of corners and checks that it is the hexagon with corners
+-(1, 0), +-(0, 1), +-(1, -1), of area 3, and that each edge is parallel to an edge of T.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.3


def rounded_square(r, n=200):
    pts = []
    for cx, cy, a0 in ((1, 0, -90), (1, 1, 0), (0, 1, 90), (0, 0, 180)):
        for t in np.linspace(math.radians(a0), math.radians(a0 + 90), n):
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return np.array(pts)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


RS = rounded_square(R, 4000)
assert abs(area(RS) - (1 + 4 * R + math.pi * R**2)) < 1e-6

TRI = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
D = np.array([p - q for p in TRI for q in TRI])


def hull(P):
    """The convex hull of P, counterclockwise (Andrew's monotone chain)."""
    P = sorted(map(tuple, P))

    def half(pts):
        out = []
        for p in pts:
            while len(out) >= 2 and cross(np.subtract(out[-1], out[-2]), np.subtract(p, out[-2])) <= 1e-12:
                out.pop()
            out.append(p)
        return out

    lo, up = half(P), half(P[::-1])
    return np.array(lo[:-1] + up[:-1])


HEX = hull(D)
WANT = {(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)}
assert {tuple(int(round(v)) for v in p) for p in HEX} == WANT and len(HEX) == 6
assert abs(area(HEX) - 3) < 1e-12
EDGES_T = [TRI[(i + 1) % 3] - TRI[i] for i in range(3)]
for i in range(6):
    e = HEX[(i + 1) % 6] - HEX[i]
    assert any(abs(cross(e, f)) < 1e-12 and abs(np.linalg.norm(e) - np.linalg.norm(f)) < 1e-12 for f in EDGES_T)

ALT = ("Two panels. Left: a unit square Q inside a larger square with round corners, the sum of Q and a disc of "
       "radius 0.3; a dashed circle of radius 0.3 sits at one corner of Q. Right: a right triangle T, its reflection "
       "-T through the origin, and the hexagon T - T that holds both.")


@figure("g26-cbod-sum", size=(FULL, 2.3), panels=2, cols=2, alt=ALT)
def sums(left, right):
    left.region(rounded_square(R, 40), color="accent", edge="accent")
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6)
    left.circle((1, 1), R, color="muted", dash="dashed", width=0.5)
    left.point((1, 1), r=1.0)
    left.label((0.5, 0.5), "Q", pos="center")
    left.label((0.5, -R), "Q + rB", pos="below")
    right.region(HEX, color="accent", edge="accent")
    right.polygon(TRI, color="ink", width=0.6)
    right.polygon(-TRI, color="ink", width=0.6, dash="dashed")
    right.point((0, 0), r=1.0)
    right.label((0.3, 0.3), "T", pos="center")
    right.label((-0.3, -0.3), "-T", pos="center")
    right.label((0.5, -0.55), "T - T", pos="center")
