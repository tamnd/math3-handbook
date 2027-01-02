"""D15, Chapter 12, fig:jsv-classes. The n^2 + 1 = 10 classes of states for the graph K_{3,3} minus a perfect
matching, the graph of the matrix J - I with n = 3.

The program lists the perfect matchings of the graph (the 2 permutations without a fixed point) and, for each
pair (u, v), the near-perfect matchings with the holes u and v. It checks that each class M(u, v) has exactly
one matching, so the ideal weights are w*(u, v) = 2 / 1 = 2, and that under these weights each of the 10 classes
has the probability 1/10 (exact fractions), as ex:jsv-ideal-derangement says.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 3
EDGES = [(i, j) for i in range(N) for j in range(N) if i != j]


def matchings(rows, cols):
    out = []
    for p in itertools.permutations(cols):
        m = list(zip(rows, p))
        if all(i != j for i, j in m):
            out.append(m)
    return out


PERFECT = matchings(range(N), range(N))
assert len(PERFECT) == 2
NEAR, COUNT = {}, {}
for u in range(N):
    for v in range(N):
        ms = matchings([i for i in range(N) if i != u], [j for j in range(N) if j != v])
        assert len(ms) == 1
        NEAR[(u, v)], COUNT[(u, v)] = ms[0], len(ms)
WSTAR = {k: Fraction(len(PERFECT), COUNT[k]) for k in NEAR}
assert all(w == 2 for w in WSTAR.values())
Z = len(PERFECT) + sum(WSTAR[k] * COUNT[k] for k in NEAR)
assert Fraction(len(PERFECT), Z) == Fraction(1, 10)
assert all(WSTAR[k] * COUNT[k] / Z == Fraction(1, 10) for k in NEAR)

SX, SY = 0.32, 0.55


def mini(c, ox, oy, m, holes=()):
    for i, j in EDGES:
        inm = (i, j) in m
        c.segment((ox + SX * i, oy + SY), (ox + SX * j, oy), color="accent" if inm else "muted",
                  width=style.CURVE * 1.5 if inm else style.CONSTR)
    for i in range(N):
        c.point((ox + SX * i, oy + SY), r=1.6, hollow=("u", i) in holes)
        c.point((ox + SX * i, oy), r=1.6, hollow=("v", i) in holes)


ALT = ("On the left a box with the title M holds two small drawings. Each drawing has three dots in a top row for "
       "the rows and three dots in a bottom row for the columns, six thin grey edges that join each top dot to "
       "the two bottom dots not below it, and three thick coloured edges that form a perfect matching; the two "
       "drawings show the two perfect matchings. On the right a 3 by 3 grid of the same small drawings, with "
       "the labels u_1, u_2, u_3 on the left of the rows of the grid and v_1, v_2, v_3 above its columns. The "
       "drawing in place (u_i, v_j) has two thick edges and two open dots, the top dot i and the bottom dot j, "
       "its holes. Each of the ten drawings is one whole class.")


@figure("d15-jsv-classes", size=(0.95 * FULL, 2.3), alt=ALT)
def draw(c):
    c.rounded_rect(-0.25, 0.85, 2.05, 1.9, 0.12, color="ink", width=style.CTRL)
    c.label((0.9, 1.9), r"\mathcal{M}", pos="above", size="footnotesize", gap=3.0)
    for k, m in enumerate(PERFECT):
        mini(c, 0.05 + 1.1 * k, 1.1, m)
    GX, GY = 3.0, 0.0
    for u in range(N):
        for v in range(N):
            ox, oy = GX + 1.05 * v, GY + 0.95 * (N - 1 - u)
            mini(c, ox, oy, NEAR[(u, v)], holes={("u", u), ("v", v)})
        c.label((GX - 0.15, GY + 0.95 * (N - 1 - u) + SY / 2), f"u_{u + 1}", pos="left", size="scriptsize",
                gap=3.0)
    for v in range(N):
        c.label((GX + 1.05 * v + SX, GY + 0.95 * (N - 1) + SY + 0.1), f"v_{v + 1}", pos="above",
                size="scriptsize", gap=3.0)
