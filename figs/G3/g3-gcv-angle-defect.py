"""G3, Chapter 6, fig:gcv-angle-defect.

Left: a vertex x_i = (0, 0, 0.7) of a mesh with five triangles around it; the other corners lie on the unit circle
in the plane z = 0 at the angles 0, 75, 140, 220 and 290 degrees. Right: the same five triangles cut along one edge
and laid flat in the plane, each keeping its side lengths. The angles at x_i add up to less than 2 pi, and the gap
is the angle defect D_i = 2 pi minus the sum (def:gcv-angle-defect), here about 1.26.

The method: the program computes the five angles at the vertex from the dot products of the edge vectors, lays the
triangles down one after the other with the vertex at the origin, and checks that the side lengths are kept and that
the gap between the first and the last edge is D_i.
"""

import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure

APEX = np.array([0.0, 0.0, 0.7])
DEG = [0, 75, 140, 220, 290]
RING = [np.array([math.cos(math.radians(d)), math.sin(math.radians(d)), 0.0]) for d in DEG]


def angle(p, q):
    return math.acos(p @ q / (np.linalg.norm(p) * np.linalg.norm(q)))


EDGES = [r - APEX for r in RING]
THETA = [angle(EDGES[k], EDGES[(k + 1) % 5]) for k in range(5)]
DEFECT = 2 * math.pi - sum(THETA)
# the flat layout: the edge k makes the angle THETA[0] + ... + THETA[k-1] with the x-axis
PHI = np.concatenate([[0.0], np.cumsum(THETA)])
FLAT = [np.linalg.norm(EDGES[k % 5]) * np.array([math.cos(PHI[k]), math.sin(PHI[k])]) for k in range(6)]
for k in range(5):
    side = np.linalg.norm(RING[(k + 1) % 5] - RING[k])
    assert abs(np.linalg.norm(FLAT[k + 1] - FLAT[k]) - side) < 1e-12
assert abs(2 * math.pi - PHI[5] - DEFECT) < 1e-12 and 1.2 < DEFECT < 1.3
ALT = ("Two panels. Left: a low five-sided pyramid seen from the side, its apex marked as the vertex. Right: the five "
       "triangles of the pyramid laid out flat around a point, like a fan; they do not close up, and the wedge left "
       "open between the first and the last edge is marked as the angle defect.")


@figure("g3-gcv-angle-defect", size=(FULL * 0.85, 2.2), panels=2, share=False, view=(-60, 25), alt=ALT)
def defect(a, b):
    s = Scene(a)
    for k in range(5):
        tri = np.array([[APEX, APEX], [RING[k], RING[(k + 1) % 5]]])
        s.surface(tri, color="accent", edge="ink", width=0.5, k=(0.3, 0.85))
    s.dot(APEX, r=0.04, color="ink", bias=0.3)
    s.draw()
    a.label(APEX, r"\mathbf{x}_i", pos="above", size="footnotesize")
    b.camera = None
    for k in range(5):
        b.region([(0, 0), tuple(FLAT[k]), tuple(FLAT[k + 1])], color="accent", k=0.65, edge="ink", width=0.5)
    b.arc((0, 0), 0.35, math.degrees(PHI[5]), 360, color="ink", width=0.6)
    mid = (PHI[5] + 2 * math.pi) / 2
    b.label((0.35 * math.cos(mid), 0.35 * math.sin(mid)), r"D_i", pos="right", size="footnotesize")
    b.point((0, 0), label=r"\mathbf{x}_i", pos="below left")
