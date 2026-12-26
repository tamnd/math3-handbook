"""C7, Chapter 2, fig:pldy-faces. The faces of a pyramid, of an unbounded polyhedron, and of a strip.

The program lists the faces of the pyramid -x3 <= 0, +-x1 + x3 <= 1, +-x2 + x3 <= 1 as the sets of its corners that
are tight in a set of rows, and counts 5 corners, 8 edges and 5 sides, with four sides through the top. For the
polyhedron x >= 0, x1 + x2 >= 1 it checks the two corners and that the three edges are a segment and two rays. The
strip 0 <= x1 <= 1 has two rows of rank 1, so it has no corner."""

from itertools import combinations, product

from mhb.figlib import FULL, figure

A = [(0, 0, -1), (1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)]
B = [0, 1, 1, 1, 1]
TOP = (0, 0, 1)
P = [(1, 1, 0), (-1, 1, 0), (-1, -1, 0), (1, -1, 0), TOP]


def tight(x):
    return {i for i in range(5) if sum(p * q for p, q in zip(A[i], x)) == B[i]}


assert all(sum(p * q for p, q in zip(a, x)) <= b for a, b in zip(A, B) for x in P)
FACES = set()
for k in range(6):
    for rows in combinations(range(5), k):
        FACES.add(frozenset(x for x in P if set(rows) <= tight(x)))
FACES.discard(frozenset())
BY = {}
for f in FACES:
    BY.setdefault(len(f), []).append(f)
EDGES = BY[2]
SIDES = BY[3] + [f for f in BY[4]]
assert len(BY[1]) == 5 and len(EDGES) == 8 and len(SIDES) == 5 and len(FACES) == 19
assert sum(TOP in f for f in SIDES) == 4

U = [((-1, 0), 0), ((0, -1), 0), ((-1, -1), -1)]
for v, t in (((1, 0), {1, 2}), ((0, 1), {0, 2})):
    assert {i for i, (a, b) in enumerate(U) if a[0] * v[0] + a[1] * v[1] == b} == t
for v, d in (((1, 0), (1, 0)), ((0, 1), (0, 1))):          # the two rays stay inside for all steps
    assert all(a[0] * d[0] + a[1] * d[1] <= 0 for a, b in U)
assert all(a[0] * x + a[1] * y > b for a, b in [U[2]] for x, y in product((0,), (0,)))

ALT = ("Three panels. (a) A pyramid with a square base and five marked corners; four sides meet at the top. (b) An "
       "unbounded region of the plane with two marked corners (1, 0) and (0, 1), a segment between them, and two rays "
       "along the axes. (c) A vertical strip between two dashed lines, without corners.")


@figure("c7-pldy-faces", size=(FULL, 2.1), panels=3, view=(-68, 20), alt=ALT)
def faces(a, b, c):
    a.polygon3(P[:4], k=0.8, opacity=0.6, edge=None)
    hidden = {frozenset((P[0], P[1])), frozenset((P[1], P[2])), frozenset((P[1], TOP))}
    assert hidden <= set(EDGES)
    for f in EDGES:
        p, q = sorted(f)
        if f in hidden:
            a.segment3(p, q, color="muted", width=0.7, dash="dotted")
    a.polygon3([P[2], P[3], TOP], color="accent", k=0.8, opacity=0.6, edge=None)
    a.polygon3([P[3], P[0], TOP], color="accent", k=0.7, opacity=0.6, edge=None)
    for f in EDGES:
        p, q = sorted(f)
        if f not in hidden:
            a.segment3(p, q, color="ink", width=1.0)
    for v in P:
        a.point(v, color="ink")
    a.caption = "a pyramid"
    m = 2.2
    b.view(-0.35, 2.5, -0.35, 2.5)
    b.region([(1, 0), (m, 0), (m, m), (0, m), (0, 1)], color="accent", k=0.85)
    b.segment((1, 0), (0, 1), color="ink", width=1.0)
    b.arrow((1, 0), (m + 0.2, 0), color="ink", width=1.0)
    b.arrow((0, 1), (0, m + 0.2), color="ink", width=1.0)
    b.point((1, 0), color="ink", label="(1, 0)", pos="below", size="scriptsize")
    b.point((0, 1), color="ink", label="(0, 1)", pos="below left", size="scriptsize")
    b.caption = "two corners"
    c.view(-0.95, 1.95, -1.4, 1.4)
    c.region([(0, -1.2), (1, -1.2), (1, 1.2), (0, 1.2)], color="accent", k=0.85)
    for x in (0, 1):
        c.segment((x, -1.35), (x, 1.35), color="ink", width=1.0, dash="dashed")
    c.label((-0.08, 0), "x_1 = 0", pos="left", size="scriptsize")
    c.label((1.08, 0), "x_1 = 1", pos="right", size="scriptsize")
    c.caption = "no corner"
