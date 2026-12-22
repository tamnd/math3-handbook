"""A9, Chapter 7, fig:rsys-b3. The eighteen roots of B_3 in a cube.

The program lists the vectors with coordinates in {-1, 0, 1} and one or two nonzero coordinates, checks the number 18
with 12 long and 6 short roots, and that they are the middles of the edges and of the faces of the cube with the corners
(+-1, +-1, +-1).
"""

from itertools import combinations, product

from mhb.figlib import figure


def add(*vs):
    return tuple(sum(x) for x in zip(*vs))


def dot3(u, v):
    return sum(x * y for x, y in zip(u, v))


ROOTS = [v for v in product((-1, 0, 1), repeat=3) if dot3(v, v) in (1, 2)]
SHORT = [v for v in ROOTS if dot3(v, v) == 1]
LONG = [v for v in ROOTS if dot3(v, v) == 2]
assert (len(ROOTS), len(SHORT), len(LONG)) == (18, 6, 12)
CUBE = list(product((-1, 1), repeat=3))
CUBE_EDGES = [(p, q) for p, q in combinations(CUBE, 2) if sum(a != b for a, b in zip(p, q)) == 1]
assert set(LONG) == {tuple(x // 2 for x in add(p, q)) for p, q in CUBE_EDGES}
FACES = [[v for v in CUBE if v[i] == s] for i in range(3) for s in (-1, 1)]
assert set(SHORT) == {tuple(x // 4 for x in add(*f)) for f in FACES}

ALT = ("A cube in gray with its center at the origin, seen from the side. Twelve long arrows in ink go from the center to "
       "the middles of the twelve edges. Six short arrows in the accent color go to the centers of the six faces. "
       "Together they are the eighteen roots of B_3. The short roots epsilon_1, epsilon_2 and epsilon_3 are labeled.")


@figure("a9-rsys-b3", size=(3.2, 3.1), alt=ALT, view=(28, 18))
def b3(c):
    for p, q in CUBE_EDGES:
        c.segment3(p, q, color="muted", width=0.6)
    o = (0, 0, 0)
    for v in LONG:
        c.arrow3(o, v, color="ink", width=0.7)
    for v in SHORT:
        i = max(range(3), key=lambda k: v[k])
        label = rf"\varepsilon_{i + 1}" if sum(v) == 1 else None
        c.arrow3(o, v, color="accent", width=1.4, label=label, halo=True)
