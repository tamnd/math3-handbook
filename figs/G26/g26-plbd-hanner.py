"""G26, Chapter 10, fig:plbd-hanner. The two Hanner polytopes in space.

The cube I x I x I = [-1, 1]^3 and the cross-polytope I + I + I (free sum) = {|y_1| + |y_2| + |y_3| <= 1}. The
program builds the faces, checks that each vertex of one body gives a facet <v, y> = 1 of the other, and checks the
volume product 8 * 4/3 = 4^3/3!.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure

CUBE_V = np.array(list(itertools.product((-1, 1), repeat=3)), dtype=float)
OCTA_V = np.array([s * e for e in np.eye(3) for s in (1, -1)])

CUBE_F = []
for k in range(3):
    for s in (-1, 1):
        a, b = [j for j in range(3) if j != k]
        quad = []
        for ua, ub in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = np.zeros(3)
            p[k], p[a], p[b] = s, ua, ub
            quad.append(p)
        CUBE_F.append(np.array(quad))
OCTA_F = [np.array([sx * np.eye(3)[0], sy * np.eye(3)[1], sz * np.eye(3)[2]])
          for sx, sy, sz in itertools.product((1, -1), repeat=3)]

# each vertex of the cube is the normal of a facet of the octahedron with <v, y> = 1 on it, and conversely
for f in OCTA_F:
    nrm = np.sign(f.sum(axis=0))
    assert any(np.allclose(nrm, v) for v in CUBE_V)
    assert np.allclose(f @ nrm, 1)
assert np.max(np.abs(OCTA_V @ CUBE_V.T)) <= 1 + 1e-12
for f in CUBE_F:
    nrm = f.mean(axis=0)
    assert any(np.allclose(nrm, v) for v in OCTA_V)
    assert np.allclose(f @ nrm, 1)
assert np.allclose(8 * 4 / 3, 4 ** 3 / math.factorial(3))

ALT = ("Two solids drawn in perspective. Left: a cube, labelled I times I times I. Right: a regular octahedron, "
       "the cross-polytope, labelled I free sum I free sum I.")


@figure("g26-plbd-hanner", size=(3.7, 2.0), panels=2, view=(-55.0, 20.0), alt=ALT)
def hanner(a, b):
    for f in CUBE_F:
        a.polygon3(f, fill="accent", k=0.4, opacity=0.35, edge="ink")
    for f in OCTA_F:
        b.polygon3(f, fill="accent", k=0.4, opacity=0.35, edge="ink")
    a.label((0, 0, -1.6), r"I \times I \times I", pos="below", gap=8)
    b.label((0, 0, -1.6), r"I \oplus I \oplus I", pos="below", gap=8)
