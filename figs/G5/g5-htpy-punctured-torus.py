"""G5, Chapter 1, fig:htpy-punctured-torus. The torus minus a point retracts onto a figure eight.

(a) The square [-1, 1]^2 of the torus, with a hole of radius 0.25 at the centre. The arrows push each point out along
its ray from the centre onto the boundary: x goes to x / |x|_max, where |x|_max = max(|x_1|, |x_2|). Sixteen rays are
drawn. (b) The boundary with the word a b a^{-1} b^{-1}, read counterclockwise from the lower left corner, and its
image in the torus. The program checks that the radial map fixes the boundary, that it sends every point of the
square outside the hole to the boundary, and that the gluing of the word puts all four corners in one class, so the
boundary becomes two circles a and b with one common point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HOLE = 0.25


def push(x):
    x = np.asarray(x, float)
    return x / np.max(np.abs(x))


RAYS = [2 * math.pi * k / 16 + math.pi / 16 for k in range(16)]
for a in RAYS:
    d = np.array([math.cos(a), math.sin(a)])
    for s in (HOLE + 0.01, 0.5, 0.9):
        assert abs(np.max(np.abs(push(s * d))) - 1) < 1e-12
for p in [(1, 0.3), (-0.2, 1), (-1, -1)]:
    assert np.allclose(push(p), p)

# The corners of the square and the gluing of the word a b a^{-1} b^{-1}: bottom edge a and top edge a both run left to
# right, left edge b and right edge b both run bottom to top. Glue the starts and the ends of equal letters.
LL, LR, UR, UL = "LL", "LR", "UR", "UL"
EDGES = {"a": [(LL, LR), (UL, UR)], "b": [(LL, UL), (LR, UR)]}
parent = {v: v for v in (LL, LR, UR, UL)}


def find(v):
    while parent[v] != v:
        v = parent[v]
    return v


for (s1, e1), (s2, e2) in EDGES.values():
    parent[find(s2)] = find(s1)
    parent[find(e2)] = find(e1)
assert len({find(v) for v in parent}) == 1

ALT = ("Two pictures. On the left a square with a small hole in the centre and sixteen arrows that point from the "
       "hole outward to the sides. The sides carry arrows: the bottom and top marked a, the left and right marked b. "
       "On the right the boundary square with its four corners marked by one kind of dot, and an arrow to a figure "
       "eight made of a loop a and a loop b.")


def edge_marks(c, s=1.0, ox=0.0):
    """The four sides of the square of side 2 s at x offset ox, with arrows and the letters a and b."""
    P = {LL: (ox - s, -s), LR: (ox + s, -s), UR: (ox + s, s), UL: (ox - s, s)}
    for letter, pairs in EDGES.items():
        for p, q in pairs:
            p, q = np.array(P[p]), np.array(P[q])
            c.segment(p, q, color="ink", width=1.0)
            c.arrow(p + 0.45 * (q - p), p + 0.6 * (q - p), width=0.9)
            m = (p + q) / 2
            pos = "below" if p[1] == q[1] and p[1] < 0 else "above" if p[1] == q[1] else \
                "left" if p[0] < ox else "right"
            c.label(m, letter, pos=pos, size="footnotesize")
    return P


@figure("g5-htpy-punctured-torus", size=(FULL * 0.85, 2.2), panels=2, ratios=(1, 1.7), alt=ALT)
def plot(a, b):
    a.region([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="accent")
    edge_marks(a)
    a.circle((0, 0), HOLE, color="ink", width=0.6, fill="white")
    for t in RAYS:
        d = np.array([math.cos(t), math.sin(t)])
        q = push(d)
        a.arrow(0.35 * d, 0.35 * d + 0.82 * (q - 0.35 * d), color="muted", width=0.5)
    P = edge_marks(b, 0.8, 0.0)
    for v in P.values():
        b.point(v, r=1.8, color="accent")
    b.arrow((1.1, 0), (1.55, 0), width=0.6)
    cx, r = 2.85, 0.55
    b.circle((cx - r, 0), r, color="accent", width=1.2)
    b.circle((cx + r, 0), r, color="accent", width=1.2)
    b.arrow((cx - r, r), (cx - r + 0.01, r), color="accent", width=1.0)
    b.arrow((cx + r, r), (cx + r + 0.01, r), color="accent", width=1.0)
    b.label((cx - r, r), "a", pos="above", size="footnotesize")
    b.label((cx + r, r), "b", pos="above", size="footnotesize")
    b.point((cx, 0), r=1.8, color="accent")
