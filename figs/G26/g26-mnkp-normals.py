"""G26, Chapter 11, fig:mnkp-normals. The tetrahedron T = conv{0, sqrt2 e1, sqrt2 e2, sqrt2 e3}, its unit outer
normals and the areas of its facets.

The three facets in the planes of the coordinates are right triangles with legs sqrt 2 and the area 1, with the
normals -e1, -e2, -e3. The fourth facet is an equilateral triangle with the side 2 and the area sqrt 3, with the
normal (1, 1, 1)/sqrt 3. The program computes each normal as a cross product, checks that it points away from the
centroid, checks the areas, and checks Minkowski's condition: the sum of the areas times the normals is 0. Each
normal is drawn from the centroid of its facet, with the area at its tip. Two facets face the eye: the slanted one
and the one in the plane x_2 = 0.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure

r2 = math.sqrt(2)
VERT = [np.zeros(3), np.array((r2, 0, 0)), np.array((0, r2, 0)), np.array((0, 0, r2))]
FACETS = [(0, 2, 3), (0, 1, 3), (0, 1, 2), (1, 2, 3)]   # opposite to the vertices 1, 2, 3 and 0
CEN = sum(VERT) / 4

NORMALS, AREAS, CENTRES = [], [], []
for f in FACETS:
    p, q, r = (VERT[i] for i in f)
    n = np.cross(q - p, r - p)
    ar = np.linalg.norm(n) / 2
    n = n / np.linalg.norm(n)
    c = (p + q + r) / 3
    if np.dot(n, c - CEN) < 0:
        n = -n
    NORMALS.append(n)
    AREAS.append(ar)
    CENTRES.append(c)

assert np.allclose(NORMALS[:3], [(-1, 0, 0), (0, -1, 0), (0, 0, -1)])
assert np.allclose(NORMALS[3], np.ones(3) / math.sqrt(3))
assert np.allclose(AREAS, [1, 1, 1, math.sqrt(3)])
assert np.allclose(sum(a * n for a, n in zip(AREAS, NORMALS)), 0.0)

VIEW = (-50.0, 25.0)
a_, e_ = map(math.radians, VIEW)
EYE = np.array((math.cos(e_) * math.cos(a_), math.cos(e_) * math.sin(a_), math.sin(e_)))
FRONT = [float(np.dot(n, EYE)) > 0 for n in NORMALS]
assert FRONT == [False, True, False, True]

ALT = ("A tetrahedron with one corner at the origin and three corners on the coordinate axes at the "
       "distance square root of 2. From the middle of each of the four faces an arrow points out of the solid. The "
       "arrows on the three faces in the coordinate planes carry the number 1, and the arrow on the slanted face, "
       "which points up and to the right, carries the square root of 3.")

LAB = ["1", "1", "1", r"\sqrt3"]
POS = ["left", "below left", "below", "above right"]
SCALE = 0.6


@figure("g26-mnkp-normals", size=(HALF, 2.4), view=VIEW, alt=ALT)
def normalsfig(a):
    for f, fr in zip(FACETS, FRONT):
        a.polygon3([VERT[i] for i in f], fill="accent", k=0.85 if fr else 0.95, opacity=0.7, edge="ink", width=0.6)
    for n, c, lab, pos in zip(NORMALS, CENTRES, LAB, POS):
        a.arrow3(c, c + SCALE * n, color="accent", label=lab, pos=pos)
    a.label(VERT[0], "0", pos="below left", size="footnotesize")
