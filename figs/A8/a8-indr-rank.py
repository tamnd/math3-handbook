"""A8, Chapter 5, fig:indr-rank. The orbits of S_4 on ordered pairs of points and on ordered pairs of edges.

The program builds S_4 as permutations of {1, 2, 3, 4}, finds the orbits on the 16 ordered pairs of points and on the
36 ordered pairs of edges by closing each pair under the group, and checks that the orbits are exactly the classes
"equal" and "different" for points (sizes 4 and 12), and "equal", "with a common vertex" and "opposite" for edges
(sizes 6, 24 and 6). Each cell of the grids gets the color of its orbit.
"""

import itertools

from mhb.figlib import FULL, figure

G = list(itertools.permutations((1, 2, 3, 4)))
EDGES = [frozenset(e) for e in itertools.combinations((1, 2, 3, 4), 2)]


def orbit_of(pair, f):
    return frozenset((f(g, pair[0]), f(g, pair[1])) for g in G)


def on_point(g, i):
    return g[i - 1]


def on_edge(g, e):
    return frozenset(g[i - 1] for i in e)


P_ORB = {orbit_of(p, on_point) for p in itertools.product((1, 2, 3, 4), repeat=2)}
E_ORB = {orbit_of(p, on_edge) for p in itertools.product(EDGES, repeat=2)}


def p_kind(a, b):
    return 0 if a == b else 1


def e_kind(a, b):
    return 0 if a == b else (1 if a & b else 2)


assert len(P_ORB) == 2 and len(E_ORB) == 3
for orb in P_ORB:
    assert len({p_kind(*p) for p in orb}) == 1
for orb in E_ORB:
    assert len({e_kind(*p) for p in orb}) == 1
P_SIZE = [sum(p_kind(a, b) == k for a in (1, 2, 3, 4) for b in (1, 2, 3, 4)) for k in (0, 1)]
E_SIZE = [sum(e_kind(a, b) == k for a in EDGES for b in EDGES) for k in (0, 1, 2)]
assert P_SIZE == [4, 12] and E_SIZE == [6, 24, 6]

ALT = ("Left: a 4 by 4 grid of cells for the ordered pairs of points 1 to 4; the diagonal cells have one color and "
       "the others a second color, with the counts 4 and 12. Right: a 6 by 6 grid for the ordered pairs of edges 12, "
       "13, 14, 23, 24, 34; the diagonal has the first color, pairs with a common vertex a second color, and opposite "
       "edges a third color, with the counts 6, 24 and 6.")
COL = ["series1", "series2", "series3"]
ENAME = ["".join(str(i) for i in sorted(e)) for e in EDGES]


def cell(c, x, y, s, col):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=f"{col}!35", color=col, width=0.4)


@figure("a8-indr-rank", size=(FULL, 2.4), alt=ALT)
def rank(c):
    s = 0.36
    for i in range(4):
        for j in range(4):
            cell(c, j * s, (3 - i) * s, s, COL[p_kind(i, j)])
        c.label((-0.2, (3 - i) * s + s / 2), str(i + 1), pos="center", size="scriptsize")
        c.label((i * s + s / 2, 4 * s + 0.15), str(i + 1), pos="center", size="scriptsize")
    for k in range(2):
        cell(c, 0.0, -0.55 - 0.4 * k, 0.25, COL[k])
        c.text((0.4, -0.43 - 0.4 * k), ["equal", "different"][k] + f": {P_SIZE[k]}", pos="right", size="scriptsize")
    x0 = 3.4
    for i, a in enumerate(EDGES):
        for j, b in enumerate(EDGES):
            cell(c, x0 + j * s, (5 - i) * s - 0.7, s, COL[e_kind(a, b)])
        c.label((x0 - 0.25, (5 - i) * s - 0.7 + s / 2), ENAME[i], pos="center", size="scriptsize")
        c.label((x0 + i * s + s / 2, 6 * s - 0.55), ENAME[i], pos="center", size="scriptsize")
    for k in range(3):
        cell(c, x0 + 2.5, 1.0 - 0.4 * k, 0.25, COL[k])
        c.text((x0 + 2.9, 1.12 - 0.4 * k), ["equal", "common vertex", "opposite"][k] + f": {E_SIZE[k]}", pos="right",
               size="scriptsize")
