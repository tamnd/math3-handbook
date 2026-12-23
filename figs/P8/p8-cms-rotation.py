"""P8, Chapter 3, fig:cms-rotation. The path g_phi = h cos(phi) + g sin(phi) between two points of the plane.

The arrow is half of the velocity at phi = 30 degrees. The program checks that the middle of the straight path is
1/sqrt(2) times the point at 45 degrees, and that the arrow is tangent to the path.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = np.array([2.6, 0.35])
G = np.array([0.55, 1.75])


def point(p):
    return H * math.cos(p) + G * math.sin(p)


def velocity(p):
    return -H * math.sin(p) + G * math.cos(p)


PHI = math.radians(30)
assert np.allclose((G + H) / 2, point(math.pi / 4) / math.sqrt(2))
assert np.allclose((point(PHI + 1e-6) - point(PHI - 1e-6)) / 2e-6, velocity(PHI), atol=1e-6)

ALT = ("Two points h, on the right, and g, above, joined by a curved path that is a quarter of an ellipse around the "
       "origin. An arrow at a point of the path points along the path. A dashed straight segment from h to g is "
       "nearer to the origin, with its middle marked. Gray segments join h and g to the origin, and a gray "
       "dashed line goes from the origin through the middle to the point of the path at 45 degrees.")


@figure("p8-cms-rotation", size=(0.72 * FULL, 2.0), alt=ALT)
def rotation(c):
    c.view(-0.25, 3.4, -0.25, 2.3)
    c.segment((0, 0), tuple(H), color="muted", width=0.5)
    c.segment((0, 0), tuple(G), color="muted", width=0.5)
    m, q = (G + H) / 2, point(math.pi / 4)
    c.helper((0, 0), tuple(q))
    c.segment(tuple(H), tuple(G), color="ink", width=0.6, dash="dashed")
    c.curve([tuple(point(p)) for p in np.linspace(0, math.pi / 2, 61)], color="accent", width=1.4)
    p = point(PHI)
    c.arrow(tuple(p), tuple(p + velocity(PHI) / 2), color="ink", width=1.1)
    c.label(tuple(p + velocity(PHI) / 2), r"\tfrac12 \dot g_{30^\circ}", pos="above right", color="ink")
    c.point((0, 0), color="ink")
    c.label((0, 0), "0", pos="below left")
    c.point(tuple(H), color="ink")
    c.label(tuple(H), "h", pos="right")
    c.point(tuple(G), color="ink")
    c.label(tuple(G), "g", pos="above")
    c.point(tuple(p), color="accent")
    c.label(tuple(p), r"g_{30^\circ}", pos="right", color="accent")
    c.point(tuple(q), color="accent")
    c.label(tuple(q), r"g_{45^\circ}", pos="below", color="accent")
    c.point(tuple(m), color="ink")
    c.label((m[0], m[1] - 0.08), r"\tfrac12(g + h)", pos="below", size="footnotesize")
