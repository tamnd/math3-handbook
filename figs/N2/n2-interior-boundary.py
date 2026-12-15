"""N2, Chapter 2, fig:top-interior-boundary.

A set A of the plane (a smooth blob), an interior point a with a small disc inside A, a boundary point b with a
small disc that meets A and its complement, and a point c outside with a small disc that misses A.

The method: the blob is the set r <= rho(t) in polar coordinates, with rho(t) = 1 + 0.25 cos(2t) + 0.1 sin(3t). The
program checks with sample points that the disc around a lies inside, that b lies on the edge, and that the disc
around c lies outside.
"""

import math

import numpy as np

from mhb.figlib import figure


def rho(t):
    return 1 + 0.25 * math.cos(2 * t) + 0.1 * math.sin(3 * t)


def inside(p):
    return math.hypot(*p) <= rho(math.atan2(p[1], p[0]))


EDGE = [(rho(t) * math.cos(t), rho(t) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)]
A, RA = np.array([-0.3, 0.1]), 0.28
TB = math.radians(70)
B, RB = np.array([rho(TB) * math.cos(TB), rho(TB) * math.sin(TB)]), 0.2
C, RC = np.array([1.75, 0.55]), 0.22
CIRC = [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 181)]
assert all(inside(A + RA * u) for u in CIRC)
assert any(inside(B + RB * u) for u in CIRC) and not all(inside(B + RB * u) for u in CIRC)
assert not any(inside(C + RC * u) for u in CIRC) and not inside(C)
ALT = ("A shaded blob A with a solid edge. Inside it a point a has a small circle around it that lies in A. On the "
       "edge a point b has a small circle around it, partly inside A and partly outside. To the right, outside A, a "
       "point c has a small circle around it that misses A.")


@figure("n2-interior-boundary", size=(3.2, 2.3), alt=ALT)
def interior_boundary(c):
    c.region(EDGE)
    c.path(EDGE, color="accent", width=1.2, closed=True)
    c.label((0.5, -0.4), "A", pos="center", color="accent")
    for p, r, name, pos in ((A, RA, "a", "below"), (B, RB, "b", "above left"), (C, RC, "c", "right")):
        c.circle(p, r, color="ink", width=0.6, dash="dashed")
        c.point(p, rf"\mathbf{{{name}}}", pos=pos)
