"""F8, Chapter 2, fig:cpct-opening. A part of an infinite planar graph, three finite pieces, a 4-coloring of each.

The program checks that no two edges cross, that each piece is an induced subgraph with a proper 4-coloring that
needs all four colors, and that the vertex v lies in the first two pieces with the colors 1 and 3.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

MOVE = {(0, 1): (-0.05, 0.08), (1, 0): (0.06, -0.06), (2, 1): (0.08, 0.05), (1, 2): (-0.06, 0.05),
        (3, 1): (0.05, 0.07), (4, 0): (0.05, 0.04), (2, 3): (0.06, 0.06), (3, 2): (-0.07, -0.05),
        (3, 0): (-0.04, -0.05), (0, 3): (0.05, -0.05), (4, 2): (-0.03, 0.08), (2, 0): (0.0, 0.07)}
POS = {p: (p[0] + MOVE.get(p, (0, 0))[0], p[1] + MOVE.get(p, (0, 0))[1]) for p in product(range(5), range(4))}
EDGES = {frozenset((p, (p[0] + d[0], p[1] + d[1]))) for p in list(POS) for d in ((1, 0), (0, 1), (1, 1))
         if (p[0] + d[0], p[1] + d[1]) in POS}
for i, j in ((0, 0), (1, 1), (3, 0), (2, 2), (0, 2)):
    tri = [(i, j), (i + 1, j), (i + 1, j + 1)]
    name = ("m", i, j)
    POS[name] = tuple(sum(POS[t][s] for t in tri) / 3 for s in (0, 1))
    EDGES |= {frozenset((name, t)) for t in tri}
V = (1, 1)
PIECES = [
    {(0, 0): 2, (1, 0): 3, (1, 1): 1, (0, 1): 3, ("m", 0, 0): 4},
    {(1, 1): 3, (2, 1): 1, (2, 2): 2, (1, 2): 1, ("m", 1, 1): 4},
    {(3, 0): 1, (4, 0): 2, (4, 1): 3, (3, 1): 2, ("m", 3, 0): 4},
]


def side(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


for e, f in combinations(EDGES, 2):
    if not e & f:
        (a, b), (p, q) = [[POS[x] for x in s] for s in (tuple(e), tuple(f))]
        assert not (side(a, b, p) * side(a, b, q) < 0 and side(p, q, a) * side(p, q, b) < 0)
INNER = [[e for e in EDGES if e <= set(piece)] for piece in PIECES]
for piece, inner in zip(PIECES, INNER):
    assert set(piece.values()) == {1, 2, 3, 4}
    assert all(len({piece[x] for x in e}) == 2 for e in inner)
    names = list(piece)
    assert not any(all(col[names.index(x)] != col[names.index(y)] for x, y in map(tuple, inner))
                   for col in product(range(3), repeat=len(names)))
assert PIECES[0][V] == 1 and PIECES[1][V] == 3 and V not in PIECES[2]

ALT = ("Left: a graph made of triangles, with short lines at the border that show that it goes on. Three rounded "
       "frames mark pieces with five vertices each, and the first two frames share the vertex v. Right: the three "
       "pieces with numbers from 1 to 4 in the vertices. In the first piece v has the number 1, in the second 3.")


@figure("f8-cpct-opening", size=(FULL * 0.95, 2.1), alt=ALT)
def opening(c):
    frames = [(-0.27, -0.27, 1.27, 1.3), (0.73, 0.7, 2.3, 2.27), (2.7, -0.27, 4.3, 1.3)]
    for f in frames:
        c.rounded_rect(*f, 0.15, color="accent", width=0.8, fill=tint("accent", 0.9))
    for f in frames:
        c.rounded_rect(*f, 0.15, color="accent", width=0.8)
    for (i, j) in product(range(5), range(4)):
        x, y = POS[(i, j)]
        for on, d in ((i == 0, (-0.35, 0)), (i == 4, (0.35, 0)), (j == 0, (0, -0.35)), (j == 3, (0, 0.35)),
                      (i == 0 or j == 0, (-0.25, -0.25)), (i == 4 or j == 3, (0.25, 0.25))):
            if on:
                c.segment((x, y), (x + d[0], y + d[1]), color="light", width=0.7)
    for e in EDGES:
        a, b = (POS[x] for x in e)
        c.segment(a, b, color="ink", width=0.6)
    for p in POS.values():
        c.point(p, r=1.7)
    c.point(POS[V], r=2.4, color="accent")
    c.label(POS[V], "v", pos="above left", size="footnotesize", gap=3, color="accent")
    shifts = [(5.4, -0.1), (5.3, 0.95), (4.0, -0.1)]
    for piece, inner, (dx, dy) in zip(PIECES, INNER, shifts):
        at = {x: (POS[x][0] * 1.25 + dx, POS[x][1] * 1.25 + dy - (0.0 if dy < 0 else 0.35)) for x in piece}
        for e in inner:
            a, b = (at[x] for x in e)
            c.segment(a, b, color="ink", width=0.6)
        for x, p in at.items():
            own = x == V
            c.circle(p, 0.17, fill=tint("accent", 0.75) if own else "white", color="accent" if own else "ink",
                     width=0.7)
            c.label(p, str(piece[x]), pos="center", size="scriptsize")
        if V in piece:
            d, where = (0.12, "right") if piece[V] == 1 else (-0.12, "left")
            c.label((at[V][0] + d, at[V][1]), "v", pos=where, size="footnotesize", gap=3, color="accent")
