"""D2, Chapter 10, fig:pol-cube-rotations. The five kinds of rotations of a cube.

The method: the program builds the 24 rotations of the cube [-1, 1]^3 as the signed permutation matrices of
determinant 1, sorts them by the angle and the kind of the axis, and checks the counts 1, 6, 3, 8, 6. For each kind it
counts the faces that one rotation of the kind maps to themselves: 6, 2, 2, 0 and 0. It draws each cube in an oblique
view, with the fixed faces that the view shows tinted.
"""

from itertools import permutations, product

import numpy as np

from mhb.figlib import FULL, figure, style

MATS = []
for perm in permutations(range(3)):
    for signs in product((1, -1), repeat=3):
        m = np.zeros((3, 3), int)
        for i in range(3):
            m[i, perm[i]] = signs[i]
        if round(np.linalg.det(m)) == 1:
            MATS.append(m)
assert len(MATS) == 24
NORMALS = [np.array(v) for v in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]]


def kind(m):
    tr = int(np.trace(m))
    if tr == 3:
        return 0
    if tr == 1:
        return 1
    if tr == 0:
        return 3
    fixed = sum(1 for v in NORMALS if (m @ v == v).all())
    return 2 if fixed == 2 else 4


COUNTS = [sum(1 for m in MATS if kind(m) == k) for k in range(5)]
assert COUNTS == [1, 6, 3, 8, 6]
FIXED = [min(sum(1 for v in NORMALS if (m @ v == v).all()) for m in MATS if kind(m) == k) for k in range(5)]
assert FIXED == [6, 2, 2, 0, 0]

ALT = ("Five cubes in a row. All but the first have a dashed coloured axis. The first, the identity, has all its "
       "faces tinted and the count 1. The second and third have a vertical axis through the centres of the top and "
       "bottom faces, the top face tinted, and the counts 6 and 3 for the quarter and half turns. The fourth has the "
       "axis along a long diagonal and the count 8. The fifth has the axis through the midpoints of two opposite "
       "edges and the count 6. The last two have no tinted faces.")


def P(p, x0):
    x, y, z = p
    return (x0 + x + 0.42 * y, z + 0.3 * y)


VIS = {"front": [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)],
       "top": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
       "right": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]}
HIDDEN = [((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 1, 0), (0, 0, 0))]
AXES = [None, ((0.5, 0.5, -0.45), (0.5, 0.5, 1.45)), ((0.5, 0.5, -0.45), (0.5, 0.5, 1.45)),
        ((-0.3, -0.3, -0.3), (1.3, 1.3, 1.3)), ((0.5, -0.35, -0.35), (0.5, 1.35, 1.35))]
TINT = [["front", "top", "right"], ["top"], ["top"], [], []]
NAMES = ["identity", "quarter turns", "half turns", "third turns", "edge half turns"]


@figure("d2-pol-cube-rotations", size=(FULL, 1.7), alt=ALT)
def cubes(c):
    for k in range(5):
        x0 = 2.25 * k
        col = f"series{k + 1}"
        for f, pts in VIS.items():
            q = [P(p, x0) for p in pts]
            if f in TINT[k]:
                c.region(q, color=col)
            c.polygon(q, color="ink", width=style.VECTOR)
        for p, q in HIDDEN:
            c.segment(P(p, x0), P(q, x0), color="muted", width=style.CONSTR, dash="dashed")
        if AXES[k]:
            a, b = AXES[k]
            c.segment(P(a, x0), P(b, x0), color=col, width=style.VECTOR, dash="dashed")
        c.text((x0 + 0.7, -0.75), NAMES[k], size="scriptsize")
        c.text((x0 + 0.7, -1.05), str(COUNTS[k]), size="footnotesize", color=col)
