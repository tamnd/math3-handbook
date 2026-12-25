"""A9, Chapter 7, fig:rsys-a3. The twelve roots of A_3 in the coordinates of D_3, the corners of a cuboctahedron.

The program lists the vectors +-e_i +- e_j, checks that there are 12 and that they are the middles of the edges of the
cube with the corners (+-1, +-1, +-1). It finds the 24 edges of the cuboctahedron, the pairs of roots at the angle 60
degrees, and checks the base e_2 - e_3, e_1 - e_2, e_2 + e_3 of exr:rsys-a3-d3.
"""

from itertools import combinations, product

from mhb.figlib import figure


def add(*vs):
    return tuple(sum(x) for x in zip(*vs))


def dot3(u, v):
    return sum(x * y for x, y in zip(u, v))


ROOTS = [v for v in product((-1, 0, 1), repeat=3) if dot3(v, v) == 2]
CUBE = list(product((-1, 1), repeat=3))
CUBE_EDGES = [(p, q) for p, q in combinations(CUBE, 2) if sum(a != b for a, b in zip(p, q)) == 1]
assert len(ROOTS) == 12 and len(CUBE_EDGES) == 12
assert set(ROOTS) == {tuple(x // 2 for x in add(p, q)) for p, q in CUBE_EDGES}
EDGES = [(p, q) for p, q in combinations(ROOTS, 2) if dot3(p, q) == 1]     # angle 60 degrees: 2 * 1 / 2 = 1
assert len(EDGES) == 24
SIMPLE = [(0, 1, -1), (1, -1, 0), (0, 1, 1)]
assert [dot3(SIMPLE[i], SIMPLE[j]) for i, j in ((0, 1), (1, 2), (0, 2))] == [-1, -1, 0]
POS = [SIMPLE[0], SIMPLE[1], SIMPLE[2], add(*SIMPLE[:2]), add(*SIMPLE[1:]), add(*SIMPLE)]
assert set(POS) | {tuple(-x for x in v) for v in POS} == set(ROOTS)

ALT = ("A cuboctahedron seen from the side, with its 24 edges in gray. Twelve arrows go from "
       "its center to its corners, the roots of A_3. The three simple roots alpha_1, alpha_2 and alpha_3 are in the "
       "accent color and labeled. The angle between alpha_1 and alpha_3 is a right angle, and alpha_2 forms angles of "
       "120 degrees with both.")


@figure("a9-rsys-a3", size=(3.2, 3.0), alt=ALT, view=(20, 24))
def a3(c):
    for p, q in EDGES:
        c.segment3(p, q, color="muted", width=0.6)
    o = (0, 0, 0)
    for v in ROOTS:
        if v not in SIMPLE:
            c.arrow3(o, v, color="ink", width=0.7)
    for i, v in enumerate(SIMPLE):
        c.arrow3(o, v, color="accent", width=1.4, label=rf"\alpha_{i + 1}", halo=True)
