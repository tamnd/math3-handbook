"""G2, Chapter 3, fig:isp-tetrahedron-axes.

The axes of the rotations of the tetrahedron with vertices (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1) inside the cube
[-1,1]^3: three axes through the midpoints of opposite edges (the coordinate axes, half turns) and one of the four axes
through a vertex and the centre of the opposite face (turns by 2pi/3).

The method: the program checks that the half turn about each coordinate axis and the turn by 2pi/3 about each
vertex permute the vertices, and that the count 1 + 3 + 4 * 2 = 12.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure
from ispkit import shade, solid, wire

VIEW = (-50, 28)
T = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)


def turn(n, t):
    n = np.asarray(n, float) / np.linalg.norm(n)
    K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return math.cos(t) * np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * np.outer(n, n)


def permutes(R):
    return all(min(np.linalg.norm(T - R @ v, axis=1)) < 1e-9 for v in T)


rots = [np.eye(3)] + [turn(e, math.pi) for e in np.eye(3)] + [turn(v, s * 2 * math.pi / 3) for v in T for s in (1, -1)]
assert len(rots) == 12 and all(permutes(R) for R in rots)
assert all(not np.allclose(R, S) for R, S in itertools.combinations(rots, 2))

ALT = ("A cube drawn by its edges with a shaded tetrahedron inside on four of its vertices. Three lines along the "
       "coordinate axes pass through the midpoints of opposite edges of the tetrahedron. A dashed line passes "
       "through the vertex (1,1,1) and the centre of the opposite face.")


@figure("g2-isp-tetrahedron-axes", size=(2.6, 2.5), view=VIEW, alt=ALT)
def axes(c):
    Vc, Fc, _ = solid("cube")
    Vt, Ft, _ = solid("tetrahedron")
    s = math.sqrt(3)
    shade(c, Vt * s, Ft, VIEW, fill="series3", k=0.8, opacity=0.75, width=0.6, hidden=True)
    wire(c, Vc * s, Fc, VIEW, color="muted", width=0.4)
    for e in np.eye(3):
        c.segment3(-1.45 * e, 1.45 * e, color="series1", width=0.8)
    c.segment3(-T[0] / 3, T[0] * 1.3, color="series2", width=0.9, dash="dashed")
    c.point(-T[0] / 3, color="series2")
    c.label((0, 0, 1.45), r"\text{half turn}", pos="above", color="series1")
    c.label(T[0] * 1.3, r"\tfrac{2\pi}{3}", pos="right", color="series2")
