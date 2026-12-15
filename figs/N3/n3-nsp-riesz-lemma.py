"""N3, Chapter 7, fig:nsp-riesz-lemma.

The proof of Riesz's lemma in the plane with the max norm, where the unit sphere is a square. Y is a line through
0, a closed subspace. A point v lies off Y at the distance d from Y, and y0 is a point of Y with
||v - y0|| <= d/theta. The unit vector x = (v - y0)/||v - y0|| lies on the square at the distance at least theta
from Y. The band of the points at a distance less than theta from Y is shaded.

The method: the line Y has the direction (2, 1). For the max norm the distance of a point p to Y is
min_t ||p - t(2, 1)||, which the program finds by a fine search. It checks that dist(x, Y) >= theta with theta = 0.6.
"""

import math

from mhb.figlib import FULL, figure

DIR = (2.0, 1.0)
THETA = 0.6


def nmax(p):
    return max(abs(p[0]), abs(p[1]))


def dist(p):
    return min(nmax((p[0] - t * DIR[0], p[1] - t * DIR[1])) for t in [i / 2000 - 5 for i in range(20001)])


V = (0.2, 1.6)
D = dist(V)
Y0 = (0.9 * DIR[0] * 0.6, 0.9 * DIR[1] * 0.6)
L = nmax((V[0] - Y0[0], V[1] - Y0[1]))
assert L <= D / THETA
X = ((V[0] - Y0[0]) / L, (V[1] - Y0[1]) / L)
assert abs(nmax(X) - 1) < 1e-12 and dist(X) >= THETA
ALT = ("A plane with a line Y through the origin, rising to the right, and a shaded band about the line. A square "
       "of side 2 is centred at the origin: the unit sphere of the max norm. A point v above the line, a point y_0 "
       "on the line, and an arrow from the origin to a point x on the square, parallel to v - y_0 and outside the "
       "band.")


@figure("n3-nsp-riesz-lemma", size=(FULL * 0.55, 2.3), alt=ALT)
def riesz(c):
    c.view(-2.2, 2.4, -1.6, 2.0)
    t0, t1 = -1.15, 1.15
    # the band: the Minkowski sum of the segment of Y with the square of radius theta, a hexagon
    band = [(t0 * 2 + THETA, t0 - THETA), (t1 * 2 + THETA, t1 - THETA), (t1 * 2 + THETA, t1 + THETA),
            (t1 * 2 - THETA, t1 + THETA), (t0 * 2 - THETA, t0 + THETA), (t0 * 2 - THETA, t0 - THETA)]
    c.region(band, color="series1")
    c.segment((t0 * 2, t0), (t1 * 2, t1), color="series1", width=1.2)
    c.label((t1 * 2, t1), "Y", pos="right", size="footnotesize", color="series1")
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=0.8)
    c.point((0, 0), "0", pos="below right", size="scriptsize")
    c.point(V, "v", pos="above", size="scriptsize", color="series2")
    c.point(Y0, "y_0", pos="below right", size="scriptsize", color="series2")
    c.segment(Y0, V, color="series2", width=0.6, dash="dashed")
    c.arrow((0, 0), X, color="series3", width=1.0)
    c.label(X, "x", pos="above left", size="scriptsize", color="series3")
