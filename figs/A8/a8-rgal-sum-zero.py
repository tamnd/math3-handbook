"""A8, Chapter 1, fig:rgal-sum-zero. The standard representation of S_3 as the plane x + y + z = 0.

The points e_1, e_2, e_3 span a triangle in the plane x + y + z = 1, and the vector (1, 1, 1) is normal to it. The
program moves the triangle by -(1/3)(1, 1, 1) to the triangle v_i = e_i - (1/3)(1, 1, 1) and checks that the v_i lie
in the plane x + y + z = 0, that they have sum 0, that their sides have one length, and that a permutation of the
axes permutes the v_i in the same way as the e_i.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

E = np.eye(3)
ONE = np.ones(3)
V = E - ONE / 3
assert np.allclose(V @ ONE, 0)
assert np.allclose(V.sum(axis=0), 0)
assert np.allclose(E @ ONE, 1)
sides = [np.linalg.norm(V[i] - V[j]) for i, j in itertools.combinations(range(3), 2)]
assert np.allclose(sides, sides[0])
for p in itertools.permutations(range(3)):
    P = np.zeros((3, 3))
    for i in range(3):
        P[p[i], i] = 1
    assert all(np.allclose(P @ V[i], V[p[i]]) for i in range(3))

ALT = ("The three axes in space, seen from above and to the side. The points e 1, e 2, e 3 on the axes span a lightly "
       "filled triangle in the plane x plus y plus z equals 1. The vector 1, 1, 1 points out of the origin along the "
       "normal. A colored triangle with corners v 1, v 2, v 3 and center at the origin lies in the plane x plus y plus "
       "z equals 0, and dashed segments join each e i to v i.")


@figure("a8-rgal-sum-zero", size=(FULL, 2.3), view=(-20, 12), alt=ALT)
def sum_zero(c):
    c.axes3(length=1.35, color="muted")
    c.polygon3(E, fill="muted", k=0.85, opacity=0.6, edge="ink")
    c.polygon3(V, fill="accent", k=0.75, opacity=0.8, edge="accent")
    for i in range(3):
        c.segment3(E[i], V[i], color="muted", width=0.5, dash="dashed")
        c.point(E[i], f"e_{i + 1}", pos=["above right", "below right", "right"][i], size="footnotesize")
        c.point(V[i], f"v_{i + 1}", pos=["below", "left", "left"][i], color="accent", size="footnotesize")
    c.arrow3((0, 0, 0), 0.75 * ONE, color="ink")
    c.label(0.75 * ONE, "(1, 1, 1)", pos="above left", size="footnotesize")
    c.point((0, 0, 0), "0", pos="below left", size="footnotesize")
