"""C7, Chapter 9, fig:subm-hexagon. The base polytope of g(|S|) with g = 0, 3, 5, 6 in its own plane.

The program computes the greedy vector of each order and draws the plane x1 + x2 + x3 = 6 with its own distances."""

from itertools import combinations, permutations
from math import isclose, sqrt

from mhb.figlib import FULL, figure, tint

G = [0, 3, 5, 6]


def corner(order):
    x = [0, 0, 0]
    for i, e in enumerate(order):
        x[e] = G[i + 1] - G[i]
    return tuple(x)


CORNERS = {corner(p): p for p in permutations(range(3))}
assert set(CORNERS) == set(permutations((3, 2, 1)))
for x in CORNERS:
    assert all(sum(x[e] for e in S) <= G[k] for k in (1, 2, 3) for S in combinations(range(3), k)) and sum(x) == 6


def flat(x):
    return ((x[1] - x[0]) / sqrt(2), (2 * x[2] - x[0] - x[1]) / sqrt(6))


RING = [(3, 2, 1), (2, 3, 1), (1, 3, 2), (1, 2, 3), (2, 1, 3), (3, 1, 2)]
for p, q in zip(RING, RING[1:] + RING[:1]):
    assert isclose(sum((a - b) ** 2 for a, b in zip(flat(p), flat(q))), 2)

ALT = ("A regular hexagon. Its corners in turn are the vectors (3, 2, 1), (2, 3, 1), (1, 3, 2), (1, 2, 3), (2, 1, 3) and (3, 1, 2). At each "
       "corner stands its order of the elements: 1 2 3, 2 1 3, 2 3 1, 3 2 1, 3 1 2 and 1 3 2. The point (2, 2, 2) is in the middle.")


@figure("c7-subm-hexagon", size=(FULL * 0.82, 2.55), alt=ALT)
def hexagon(c):
    c.view(-3.6, 3.6, -2.15, 2.15)
    c.polygon([flat(x) for x in RING], fill=tint("accent", 0.88), color="ink", width=1.3)
    for x in RING:
        u, v = flat(x)
        side = ("below " if v < -1 else "above " if v > 1 else "") + ("left" if u < 0 else "right")
        order = r"\,".join(str(e + 1) for e in CORNERS[x])
        c.point((u, v), color="accent")
        c.label((u, v), "(" + ",".join(map(str, x)) + r")\ \ \text{order}\ " + order, pos=side, size="scriptsize")
    c.point((0, 0), "(2,2,2)", pos="right", color="ink", size="scriptsize")
