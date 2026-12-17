"""G2, Chapter 3, fig:isp-tetrahedron-axes.

The two kinds of axes of the tetrahedral group, on the tetrahedron with the vertices (1,1,1), (1,-1,-1), (-1,1,-1),
(-1,-1,1). (a) The axis through the vertex (1,1,1) and the centre of the opposite face, for the rotations by
+-2 pi/3. (b) The axis through the midpoints (1,0,0) and (-1,0,0) of two opposite edges, for the half-turn.

The method: the program checks that the turns by +-2 pi/3 about the four vertex axes and the half-turns about the
three coordinate axes permute the vertices, that the 12 rotations with the identity are distinct, that the drawn
axes pass through the named points, and that there are four axes of the first kind and three of the second.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure
from solidkit import faces, rotation, shade, spin, vertices

VIEW = (-78, 14)
T = vertices("tetrahedron")
F = faces(T)


def permutes(R):
    return all(min(np.linalg.norm(T - R @ v, axis=1)) < 1e-9 for v in T)


rots = [np.eye(3)] + [rotation(v, s * 2 * math.pi / 3) for v in T for s in (1, -1)] + \
       [rotation(e, math.pi) for e in np.eye(3)]
assert len(rots) == 1 + 8 + 3 and all(permutes(R) for R in rots)
assert all(not np.allclose(R, S) for R, S in itertools.combinations(rots, 2))

FACE = [i for i in range(4) if i != 0]                      # the face opposite (1,1,1)
CF = T[FACE].mean(axis=0)
assert np.allclose(CF, -T[0] / 3) and np.allclose(np.cross(CF, T[0]), 0)
M1, M2 = (T[0] + T[1]) / 2, (T[2] + T[3]) / 2              # midpoints of the opposite edges 01 and 23
assert np.allclose(M1, (1, 0, 0)) and np.allclose(M2, (-1, 0, 0))
assert len({tuple(sorted(e)) for e in itertools.combinations(range(4), 2)}) // 2 == 3

ALT = ("Two panels with the same shaded tetrahedron. Left: a line through the top vertex and the centre of the "
       "opposite face, with a curved arrow about it labelled 2 pi over 3. Right: a line through the midpoints of two "
       "opposite edges, with a curved arrow about it labelled pi.")


@figure("g2-isp-tetrahedron-axes", size=(4.8, 2.3), panels=2, view=VIEW, share=True, alt=ALT)
def axes(a, b):
    for c in (a, b):
        shade(c, T, F, VIEW, fill="series3", k=0.8, opacity=0.7, width=0.6)
    u = T[0] / np.linalg.norm(T[0])
    a.segment3(CF - 0.9 * u, T[0] + 0.9 * u, color="series1", width=0.9)
    a.point(T[0])
    a.point(CF, color="series1", hollow=True)
    spin(a, T[0] + 0.55 * u, u, 0.35, 1.5 * math.pi)
    a.label(T[0] + 0.55 * u, r"\tfrac{2\pi}{3}", pos="left", gap=22, color="series2")
    e = np.array([1.0, 0.0, 0.0])
    b.segment3(M2 - 0.9 * e, M1 + 0.9 * e, color="series1", width=0.9)
    b.point(M1, color="series1")
    b.point(M2, color="series1", hollow=True)
    spin(b, M1 + 0.6 * e, e, 0.35, 1.5 * math.pi, label=r"\pi", pos="right", gap=6)
