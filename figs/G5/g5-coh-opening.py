"""G5, Chapter 9, fig:coh-opening. A 1-cocycle on an annulus that is not a coboundary.

The complex has the outer triangle 0, 1, 2 at the angles 210, 330 and 90 degrees on a circle of radius 2.4, and the
inner triangle 3, 4, 5 at the angles 270, 30 and 150 degrees on a circle of radius 0.8. The six filled triangles are
{0,1,3}, {1,3,4}, {1,2,4}, {2,4,5}, {0,2,5} and {0,3,5}; the inner triangle is not filled. Each edge points from its
smaller vertex to its larger one and carries the value of f. The program checks that the triangles do not overlap
(they have the same orientation and their areas add up to the area of the annulus), that f has the sum 0 around each
filled triangle, and that the sum around the inner triangle is -1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def at(deg, r):
    return np.array([r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))])


V = {0: at(210, 2.4), 1: at(330, 2.4), 2: at(90, 2.4), 3: at(270, 0.8), 4: at(30, 0.8), 5: at(150, 0.8)}
F = {(0, 1): 2, (1, 2): -1, (0, 2): 2, (3, 4): 2, (4, 5): -3, (3, 5): 0,
     (0, 3): 1, (1, 3): -1, (1, 4): 1, (2, 4): 2, (2, 5): -1, (0, 5): 1}
TRIS = [(0, 1, 3), (1, 3, 4), (1, 2, 4), (2, 4, 5), (0, 2, 5), (0, 3, 5)]


def area(p, q, r):
    return ((q - p)[0] * (r - p)[1] - (q - p)[1] * (r - p)[0]) / 2


def delta(t):
    u, v, w = t
    return F[(v, w)] - F[(u, w)] + F[(u, v)]


assert len(F) == 12 and all(u < v for u, v in F)
assert all(tuple(sorted(e)) in F for t in TRIS for e in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])))
ccw = [area(*(V[c] for c in sorted(t, key=lambda c: math.atan2(*(V[c] - sum(V[d] for d in t) / 3)[::-1]))))
       for t in TRIS]
assert all(a > 0 for a in ccw)
assert abs(sum(abs(area(V[u], V[v], V[w])) for u, v, w in TRIS)
           - (abs(area(V[0], V[1], V[2])) - abs(area(V[3], V[4], V[5])))) < 1e-9
assert all(delta(t) == 0 for t in TRIS)
assert F[(3, 4)] + F[(4, 5)] - F[(3, 5)] == -1

ALT = ("A large triangle with the corners 0, 1, 2 and, inside it, a small triangle 3, 4, 5 turned upside down and "
       "left empty. Six edges join the two triangles, so that the ring between them is cut into six shaded "
       "triangles. Each of the twelve edges has an arrow from the smaller to the larger number and a value: 2, -1, "
       "2 on the outer triangle, 2, -3, 0 on the inner one, and 1, -1, 1, 2, -1, 1 on the edges between. The inner "
       "triangle is drawn in the accent colour.")


@figure("g5-coh-opening", size=(FULL * 0.62, 2.7), alt=ALT)
def plot(c):
    for t in TRIS:
        c.region([V[k] for k in t], color="accent", k=0.85)
    for (u, v), x in F.items():
        p, q = V[u], V[v]
        inner = u >= 3
        col = "accent" if inner else "ink"
        c.segment(p, q, color=col, width=1.1 if inner else 0.7)
        spoke = u < 3 <= v
        t = 0.36 if spoke else 0.5
        c.arrow(p + (t - 0.06) * (q - p), p + (t + 0.06) * (q - p), color=col, width=0.9)
        m = (p + q) / 2
        n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
        if spoke:
            c.label(p + 0.66 * (q - p), str(x), pos="center", size="footnotesize", halo=True)
        else:
            n = n if (n @ m > 0) == (v < 3) else -n
            c.label(m + 0.2 * n, str(x), pos="center", size="footnotesize", color=col)
    for k, p in V.items():
        if k < 3:
            c.point(p, str(k), pos=float(np.degrees(np.arctan2(p[1], p[0]))), r=1.8, size="footnotesize")
        else:
            c.point(p, r=1.8)
            c.label(p * 0.62, str(k), pos="center", size="footnotesize")
    c.view(-2.6, 2.6, -1.65, 2.7)
