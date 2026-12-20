"""A8, front matter, fig:a8-shapes. The five shapes whose symmetries give the small groups of the book.

The triangle and the square are drawn flat. The tetrahedron, the cube and the icosahedron are drawn from their
vertices: the program finds the edges as the pairs of vertices at the least distance, finds the faces, and draws an
edge dashed when both faces on it look away from the reader. It checks the numbers of vertices, edges and faces
against Euler's formula V - E + F = 2, and it checks the order of each rotation group as the number of vertices
times the number of rotations that fix a vertex.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

PHI = (1 + 5 ** 0.5) / 2
SOLIDS = {
    "tetrahedron": [(0.0, 1.0, 0.0)] + [(8 ** 0.5 / 3 * math.cos(math.radians(a)), -1 / 3,
                                         8 ** 0.5 / 3 * math.sin(math.radians(a))) for a in (100, 220, 340)],
    "cube": list(itertools.product((-1, 1), repeat=3)),
    "icosahedron": [p for a, b in itertools.product((-1, 1), repeat=2)
                    for p in ((0, a, b * PHI), (a, b * PHI, 0), (b * PHI, 0, a))],
}


def edges(vs):
    """The pairs of vertices at the least distance."""
    d = min(np.linalg.norm(np.subtract(p, q)) for p, q in itertools.combinations(vs, 2))
    return [(i, j) for i, j in itertools.combinations(range(len(vs)), 2)
            if abs(np.linalg.norm(np.subtract(vs[i], vs[j])) - d) < 1e-9]


def faces(vs):
    """The faces of a convex solid centered at 0: the sets of at least three vertices that maximize a dot product with
    the normal of a plane through three of them."""
    out = set()
    for i, j, k in itertools.combinations(range(len(vs)), 3):
        n = np.cross(np.subtract(vs[j], vs[i]), np.subtract(vs[k], vs[i]))
        if np.linalg.norm(n) < 1e-9:
            continue
        h = [float(np.dot(n, v)) for v in vs]
        top = max(h)
        if abs(h[i] - top) < 1e-9 or abs(h[i] - min(h)) < 1e-9:
            side = top if abs(h[i] - top) < 1e-9 else min(h)
            out.add(frozenset(m for m in range(len(vs)) if abs(h[m] - side) < 1e-9))
    return [f for f in out if len(f) >= 3]


ORDER = {"tetrahedron": 12, "cube": 24, "icosahedron": 60}       # the rotation groups A_4, S_4 and A_5
FIX = {"tetrahedron": 3, "cube": 3, "icosahedron": 5}           # rotations about the axis through a vertex
for name, vs in SOLIDS.items():
    V, E, F = len(vs), len(edges(vs)), len(faces(vs))
    assert V - E + F == 2, name
    assert ORDER[name] == V * FIX[name], name
assert [(len(v), len(edges(v)), len(faces(v))) for v in SOLIDS.values()] == [(4, 6, 4), (8, 12, 6), (12, 30, 20)]

# The view: turn about the vertical axis by AZ, then tilt by EL; the reader looks along -z after the turn.
AZ, EL = math.radians(28), math.radians(18)
ROT = (np.array([[1, 0, 0], [0, math.cos(EL), -math.sin(EL)], [0, math.sin(EL), math.cos(EL)]])
       @ np.array([[math.cos(AZ), 0, math.sin(AZ)], [0, 1, 0], [-math.sin(AZ), 0, math.cos(AZ)]]))


def solid(c, name, x0, r):
    """Draw the solid `name` with its center at (x0, 0) and radius r."""
    vs = np.array(SOLIDS[name], dtype=float)
    vs = vs / np.linalg.norm(vs[0]) * r
    w = vs @ ROT.T
    fs = faces(SOLIDS[name])
    front = [f for f in fs if np.mean([w[m][2] for m in f]) > 1e-9]
    for i, j in edges(SOLIDS[name]):
        seen = any(i in f and j in f for f in front)
        p, q = (x0 + w[i][0], w[i][1]), (x0 + w[j][0], w[j][1])
        if seen:
            c.segment(p, q, color="ink", width=0.7)
        else:
            c.segment(p, q, color="muted", width=0.5, dash="dashed")


def polygon(c, n, x0, r):
    """A regular n-gon with center (x0, 0) and radius r, with a flat side at the bottom."""
    a0 = math.pi / n if n % 2 == 0 else 0.0
    pts = [(x0 + r * math.sin(2 * math.pi * k / n + a0), r * math.cos(2 * math.pi * k / n + a0)) for k in range(n)]
    c.polygon(pts, color="ink", width=0.7)


SHAPES = [("triangle", "$S_3$", 0.0), ("square", "$D_4$", 2.7), ("tetrahedron", "$A_4$", 5.4),
          ("cube", "$S_4$", 8.1), ("icosahedron", "$A_5$", 10.8)]

ALT = ("Five shapes in a row, each with the name of its group below it. An equilateral triangle, labeled S_3. A "
       "square, labeled D_4. A tetrahedron, labeled A_4. A cube, labeled S_4. An icosahedron, labeled A_5. The "
       "edges at the back of the three solids are dashed.")


@figure("a8-front-shapes", size=(FULL, 1.35), alt=ALT)
def shapes(c):
    for name, group, x in SHAPES:
        if name in ("triangle", "square"):
            polygon(c, 3 if name == "triangle" else 4, x, 1.0)
        else:
            solid(c, name, x, 1.0)
        c.label((x, -1.1), group, pos="below", size="footnotesize")
