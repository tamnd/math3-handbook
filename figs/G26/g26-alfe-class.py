"""G26, Chapter 7, fig:alfe-class. A pentagon class: one edge line moves outward.

The regular pentagon K has the outer normals u_k at the angles 90 + 72k degrees and all support numbers 1. Moving the
line of u_0 out by delta changes the length of edge 0 to 2 tan(36) - 2 cot(72) delta and the lengths of its two
neighbours to 2 tan(36) + delta / sin(72). Panel (a): delta = 0.45, a pentagon of the same class. Panel (b):
delta = sqrt(5), where edge 0 shrinks to the point (0, 1 / sin 18) and the polygon becomes a quadrilateral. The
program computes the polygons as intersections of half planes and checks these lengths and the count of vertices.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ANG = [math.radians(90 + 72 * k) for k in range(5)]
U = np.array([[math.cos(a), math.sin(a)] for a in ANG])


def polygon(h, tol=1e-9):
    """The vertices of {x : <u_k, x> <= h_k}, in order, with repeated points merged."""
    pts = []
    for k in range(5):
        j = (k + 1) % 5
        p = np.linalg.solve(np.array([U[k], U[j]]), np.array([h[k], h[j]]))
        if np.all(U @ p <= np.asarray(h) + 1e-9):
            if not pts or np.linalg.norm(p - pts[-1]) > tol:
                pts.append(p)
    if len(pts) > 1 and np.linalg.norm(pts[0] - pts[-1]) < tol:
        pts.pop()
    return np.array(pts)


def edge(h, k):
    """The length of the edge with normal u_k (0 if it is a point)."""
    i, j = (k - 1) % 5, (k + 1) % 5
    a = np.linalg.solve(np.array([U[i], U[k]]), np.array([h[i], h[k]]))
    b = np.linalg.solve(np.array([U[k], U[j]]), np.array([h[k], h[j]]))
    return float(np.linalg.norm(a - b))


H0 = [1.0] * 5
SMALL = 0.45
BIG = math.sqrt(5)
HA = [1.0 + SMALL] + [1.0] * 4
HB = [1.0 + BIG] + [1.0] * 4
ELL = 2 * math.tan(math.radians(36))
assert len(polygon(H0)) == 5 and len(polygon(HA)) == 5 and len(polygon(HB)) == 4
assert math.isclose(edge(HA, 0), ELL - 2 * SMALL / math.tan(math.radians(72)))
assert math.isclose(edge(HA, 1), ELL + SMALL / math.sin(math.radians(72)))
assert math.isclose(edge(HB, 0), 0.0, abs_tol=1e-9)
TIP = (0.0, 1 / math.sin(math.radians(18)))
assert math.isclose(TIP[1], 1 + BIG)

ALT = ("Two panels. Left: a regular pentagon drawn thick and a second pentagon drawn thin, the same except that its "
       "top edge lies higher and is shorter. Right: the top edge line moved so far that the top edge is a single "
       "point; the figure is a quadrilateral with a sharp top corner, and the regular pentagon is drawn inside it.")


@figure("g26-alfe-class", size=(FULL, 2.5), panels=2, share=True, ratios=(1.0, 1.0), alt=ALT)
def classfig(a, b):
    for c in (a, b):
        c.view(-2.1, 2.1, -1.35, 3.45)
    a.region(polygon(HA), color="accent", k=0.8, edge="accent", width=0.6)
    a.polygon(polygon(H0), color="ink", width=1.4)
    a.segment((-1.9, 1 + SMALL), (1.9, 1 + SMALL), color="muted", dash="dashed")
    a.label((0, 0), "K", pos="center")
    b.region(polygon(HB), color="muted", k=0.8, edge="ink", width=1.0)
    b.polygon(polygon(H0), color="ink", width=0.6, dash="dashed")
    b.segment((-1.9, TIP[1]), (1.9, TIP[1]), color="muted", dash="dashed")
    b.point(TIP)
    b.label((0, 0), "K", pos="center")
