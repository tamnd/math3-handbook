"""D2, Chapter 9, fig:mob-subspace. The lattice of the subspaces of F_2^3.

The method: the program builds the 7 lines (one nonzero vector each) and the 7 planes (three nonzero vectors each,
closed under addition mod 2), joins a line to a plane when the plane holds its vector, and checks that each line lies
in 3 planes and each plane holds 3 lines. The plane {001, 010, 011} and its three lines are coloured.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, style

VEC = [v for v in product((0, 1), repeat=3) if any(v)]


def add(u, v):
    return tuple((x + y) % 2 for x, y in zip(u, v))


PLANES = sorted({frozenset((u, v, add(u, v))) for u, v in combinations(VEC, 2)}, key=lambda s: sorted(s))
assert len(PLANES) == 7 and all(add(u, v) in P for P in PLANES for u in P for v in P if u != v)
LINES = sorted(VEC)
EDGES = [(v, P) for v in LINES for P in PLANES if v in P]
assert len(EDGES) == 21
assert all(sum(1 for e in EDGES if e[0] == v) == 3 for v in LINES)
HOT = frozenset({(0, 0, 1), (0, 1, 0), (0, 1, 1)})
assert HOT in PLANES

ALT = ("A Hasse diagram in four rows: the zero space at the bottom, the seven lines named 001, 010, 011, 100, 101, "
       "110, 111 above it, the seven planes above those, each named by its three nonzero vectors, and the whole "
       "space at the top. Each line is joined to the three planes that hold it. The plane 001, 010, 011, the three "
       "lines 001, 010, 011 and the edges that join them to each other, to the zero space and to the whole space are "
       "coloured.")

W = 0.95


def name(v):
    return "".join(map(str, v))


@figure("d2-mob-subspace", size=(FULL, 2.6), alt=ALT)
def subspace(c):
    bot, top = (3 * W, 0), (3 * W, 3.5)
    p1 = {v: (i * W, 1.1) for i, v in enumerate(LINES)}
    p2 = {P: (i * W, 2.3) for i, P in enumerate(PLANES)}
    for v in LINES:
        hot = v in HOT
        c.segment(bot, p1[v], color="series1" if hot else "light", width=style.CURVE if hot else style.CTRL)
    for v, P in EDGES:
        hot = P == HOT
        c.segment(p1[v], p2[P], color="series1" if hot else "light", width=style.CURVE if hot else style.CTRL)
    for P in PLANES:
        hot = P == HOT
        c.segment((p2[P][0], p2[P][1] + 0.75), top, color="series1" if hot else "light", width=style.CURVE if hot else style.CTRL)
    c.point(bot)
    c.label(bot, r"\{0\}", pos="below", size="footnotesize")
    c.point(top)
    c.label(top, r"\mathbb{F}_2^3", pos="above", size="footnotesize")
    for v in LINES:
        hot = v in HOT
        c.point(p1[v], color="series1" if hot else "ink")
        c.label(p1[v], name(v), pos=16, size="scriptsize", math=False, gap=3.6, color="series1" if hot else "ink")
    for P in PLANES:
        hot = P == HOT
        x, y = p2[P]
        c.point((x, y), color="series1" if hot else "ink")
        for k, v in enumerate(sorted(P)):
            c.label((x + 0.05, y + 0.62 - 0.2 * k), name(v), pos="center", size="scriptsize", math=False,
                    color="series1" if hot else "ink")
