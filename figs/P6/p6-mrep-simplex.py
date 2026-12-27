"""P6, Chapter 8, fig:mrep-simplex. The simplices of the multiple integrals of def:mrep-multiple-integral.

(a) The triangle 0 < s_1 < s_2 < 1 in the unit square, of the area 1/2, over which a double integral I_2 runs as an
iterated integral. (b) The simplex 0 < s_1 < s_2 < s_3 < 1 in the unit cube, of the volume 1/6, drawn in an oblique
view with s_1 to the right, s_2 into the page and s_3 up; the edge on the hidden face s_1 = 0 is dashed, and the
edges of the cube at the hidden corner (0, 1, 0) are dotted. The six simplices of the orders of (s_1, s_2, s_3) fill
the cube, which the program checks with uniform points from numpy's default generator with the seed 8.
"""

import itertools
import math

import numpy as np
from mhb.figlib import FULL, figure

A, B, C, D = (0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)


def P(p):
    """The oblique view: s_1 to the right, s_2 up and to the right, s_3 up."""
    return (p[0] + 0.45 * p[1], p[2] + 0.3 * p[1])


VOL = abs(np.linalg.det(np.array([B, C, D], float) - np.array(A, float))) / 6
assert math.isclose(VOL, 1 / 6) and math.isclose(1 / 2 * 1 * 1, 0.5)
RNG = np.random.default_rng(8)
S = RNG.random((60000, 3))
COUNTS = [np.mean(np.all(np.diff(S[:, list(p)], axis=1) > 0, axis=1)) for p in itertools.permutations(range(3))]
assert np.allclose(COUNTS, 1 / 6, atol=0.01)
CUBE = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
EDGES = [(p, q) for p, q in itertools.combinations(CUBE, 2) if sum(a != b for a, b in zip(p, q)) == 1]
assert len(EDGES) == 12

ALT = ("Two panels. The first one shows the unit square with the axes s1 and s2 and the diagonal from (0, 0) to "
       "(1, 1); the triangle above the diagonal, where s1 is less than s2, is shaded. The second one shows the unit "
       "cube in an oblique view with the axes s1, s2 and s3. Inside it a shaded tetrahedron has the corners (0, 0, "
       "0), (0, 0, 1), (0, 1, 1) and (1, 1, 1); its edge from (0, 0, 0) to (0, 1, 1) lies on the hidden left face, "
       "where s1 is 0, and is dashed, and the cube edges at the hidden corner are dotted.")


@figure("p6-mrep-simplex", size=(FULL, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def simplex(a, b):
    a.axes(0, 1, 0, 1, xlabel="s_1", ylabel="s_2", xticks=[1], yticks=[1], over=0.15)
    a.region([(0, 0), (0, 1), (1, 1)], color="accent", k=0.8, edge="accent")
    a.path([(1, 0), (1, 1), (0, 1)], color="muted", width=0.4)
    a.path([(0, 0), (1, 1)], color="ink", width=0.5)
    a.label((0.3, 0.7), "s_1 < s_2", pos="center")
    for p, q in EDGES:
        b.path([P(p), P(q)], color="muted", width=0.35, dash="dotted" if (0, 1, 0) in (p, q) else "solid")
    b.region([P(A), P(B), P(C), P(D)], color="accent", k=0.8)
    for p, q in [(A, B), (B, C), (C, D), (A, D), (B, D)]:
        b.path([P(p), P(q)], color="accent", width=0.7)
    b.path([P(A), P(C)], color="accent", width=0.7, dash="dashed")
    for p, words, pos in [(A, "(0,0,0)", "below"), (B, "(0,0,1)", "left"), (C, "(0,1,1)", "above"),
                          (D, "(1,1,1)", "right")]:
        b.point(P(p), r=1.4)
        b.text(P(p), words, pos=pos, size="scriptsize")
    b.arrow(P((1, 0, 0)), P((1.3, 0, 0)), color="muted", width=0.4, label="s_1", pos="below")
    b.arrow(P((1, 1, 0)), P((1, 1.4, 0)), color="muted", width=0.4, label="s_2", pos="right")
    b.arrow(P((0, 0, 1)), P((0, 0, 1.3)), color="muted", width=0.4, label="s_3", pos="left")
