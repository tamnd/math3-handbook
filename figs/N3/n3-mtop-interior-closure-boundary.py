"""N3, Chapter 2, fig:mtop-interior-closure-boundary.

One set A of the plane in four panels: the set, its interior, its closure and its boundary. A is a region whose upper edge
belongs to A and whose lower edge does not, together with the points a_n = p + (0.9/n, 0.45/n) for n >= 1, which tend
to the point p outside A.

The method: the region is the set of the points with rho < R(t) = 1 + 0.2 cos 3t, together with the edge points with
0 <= t <= pi. The program checks that p and the points a_n lie outside the closed region, that a_n -> p, and that
some ball about p misses the closed region, so p is in the closure of A only through the points a_n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def R(t):
    return 1 + 0.2 * math.cos(3 * t)


TS = np.linspace(0, 2 * math.pi, 361)
EDGE = [(R(t) * math.cos(t), R(t) * math.sin(t)) for t in TS]
UPPER = [(R(t) * math.cos(t), R(t) * math.sin(t)) for t in TS if t <= math.pi + 1e-12]
LOWER = [(R(t) * math.cos(t), R(t) * math.sin(t)) for t in TS if t >= math.pi - 1e-12]
P = np.array([1.75, -0.95])
AN = [P + np.array([0.9, 0.45]) / n for n in range(1, 10)]


def closed_region(q):
    return math.hypot(*q) <= R(math.atan2(q[1], q[0])) + 1e-12


assert not closed_region(P) and not any(closed_region(a) for a in AN)
assert np.linalg.norm(AN[-1] - P) < 0.12
assert float(np.min(np.linalg.norm(np.array(EDGE) - P, axis=1))) > 0.5
ALT = ("Four panels of one set A, a rounded three-lobed region with a row of dots to its lower right that crowds "
       "towards a point p. First, A itself: the region shaded, its upper edge solid and its lower edge dashed, the "
       "dots, and p hollow. Second, the interior: the region shaded with its whole edge dashed, and no dots. Third, "
       "the closure: the region shaded with its whole edge solid, the dots and p filled. Fourth, the boundary: the "
       "edge only, drawn solid, with the dots and p, and no shading.")


def draw_dots(c, with_p=True):
    for a in AN:
        c.point(tuple(a), color="accent", r=1.1)
    if with_p:
        c.point(tuple(P), "p", pos="below", color="accent", r=1.5)


@figure("n3-mtop-interior-closure-boundary", size=(FULL, 1.7), panels=4, share=False, alt=ALT)
def icb(s, a, b, c):
    for cv in (s, a, b, c):
        cv.view(-1.3, 2.8, -1.4, 1.3)
    s.region(EDGE)
    s.path(UPPER, color="accent", width=1.0)
    s.path(LOWER, color="accent", width=0.8, dash="dashed")
    draw_dots(s, with_p=False)
    s.point(tuple(P), "p", pos="below", color="accent", r=1.5, hollow=True)
    s.caption = r"$A$"
    a.region(EDGE)
    a.path(EDGE, color="accent", width=0.8, dash="dashed", closed=True)
    a.caption = r"$\operatorname{int} A$"
    b.region(EDGE)
    b.path(EDGE, color="accent", width=1.0, closed=True)
    draw_dots(b)
    b.caption = r"$\overline{A}$"
    c.path(EDGE, color="accent", width=1.0, closed=True)
    draw_dots(c)
    c.caption = r"$\partial A$"
