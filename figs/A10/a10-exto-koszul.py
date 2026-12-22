"""A10, Chapter 5, fig:exto-koszul. The Koszul complex on two and on three elements.

The edge from S to S without its j-th element has the sign (-1)^(j-1). The program checks that each square has an odd
number of minus signs.
"""

from itertools import combinations

from mhb.figlib import FULL, figure


def edges(n):
    out = {}
    for k in range(1, n + 1):
        for S in combinations(range(1, n + 1), k):
            for j, x in enumerate(S):
                out[S, tuple(y for y in S if y != x)] = (x, (-1) ** j)
    return out


for n in (2, 3):
    D = edges(n)
    for S in {s for s, _ in D}:
        for a, b in combinations(S, 2):
            A, B = (tuple(y for y in S if y != z) for z in (a, b))
            T = tuple(y for y in S if y not in (a, b))
            assert D[S, A][1] * D[A, T][1] * D[S, B][1] * D[B, T][1] == -1

SQUARE = {(1, 2): (0, 0), (2,): (1.35, 0.8), (1,): (1.35, -0.8), (): (2.7, 0)}
CUBE = {(1, 2, 3): (4.2, 0), (1, 2): (5.6, 1.1), (1, 3): (5.6, 0), (2, 3): (5.6, -1.1),
        (1,): (7.2, 1.1), (2,): (7.2, 0), (3,): (7.2, -1.1), (): (8.6, 0)}
ALT = ("Left: a square with the vertices 12, 2, 1 and the empty set. The edges have the names x1, minus x2, x2 and "
       "x1, and the edge from 12 to 1 is colored. Right: a cube with the vertices 123, then 12, 13, 23, then 1, 2, "
       "3, then the empty set. The colored edges go from 123 to 13, from 12 to 1, from 13 to 1 and from 23 to 2.")
assert {e for e, (_, s) in edges(3).items() if s < 0} == {((1, 2, 3), (1, 3)), ((1, 2), (1,)), ((1, 3), (1,)),
                                                          ((2, 3), (2,))}


@figure("a10-exto-koszul", size=(FULL, 2.3), alt=ALT)
def koszul(c):
    for n, pos in ((2, SQUARE), (3, CUBE)):
        for (S, T), (x, s) in edges(n).items():
            (x0, y0), (x1, y1) = pos[S], pos[T]
            d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            u = ((x1 - x0) / d, (y1 - y0) / d)
            r0, r1 = 0.2 + 0.06 * len(S), 0.24
            c.arrow((x0 + r0 * u[0], y0 + r0 * u[1]), (x1 - r1 * u[0], y1 - r1 * u[1]),
                    color="accent" if s < 0 else "ink", width=1.0)
            if n == 2:
                c.label(((x0 + x1) / 2, (y0 + y1) / 2), ("-" if s < 0 else "") + f"x_{x}", size="small",
                        pos=("above" if y0 + y1 > 0 else "below") + (" left" if x1 < 2 else " right"),
                        color="accent" if s < 0 else "ink")
        for S, p in pos.items():
            c.label(p, "".join(map(str, S)) or r"\varnothing", pos="center")
