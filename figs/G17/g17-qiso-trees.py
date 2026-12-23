"""G17, Chapter 2, fig:qiso-trees.

Left: the tree with valence 3 to the distance 5 from the middle of its central edge, with the perfect matching of the
proof that starts with this edge. The vertices have the distances 1/2, 3/2, ..., 9/2, and the last half edges end at the
distance 5. Right: the tree that is left when each matching edge shrinks to a point, to the distance 2 from the point
of the central edge, with half of each edge that leaves this ball.

The program checks that each vertex is an end of exactly one matching edge, and that each vertex on the right whose
matching edge has both ends on the left and is not at the border has the valence 4.
"""

import math

from mhb.figlib import FULL, figure

DEPTH = 4   # a vertex is (side, word in 0, 1), of length at most DEPTH


def children(v):
    return [(v[0], v[1] + (i,)) for i in (0, 1)]


def place(v):
    lo, hi = (-90.0, 90.0) if v[0] == 0 else (90.0, 270.0)
    for i in v[1]:
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if i == 0 else (mid, hi)
    t = math.radians((lo + hi) / 2)
    r = len(v[1]) + 0.5
    return (r * math.cos(t), r * math.sin(t))


levels = [[(0, ()), (1, ())]]
for _ in range(DEPTH):
    levels.append([w for v in levels[-1] for w in children(v)])
VERTS = [v for lev in levels for v in lev]
ROOT = (levels[0][0], levels[0][1])
MATCH = {levels[0][0]: levels[0][1], levels[0][1]: levels[0][0]}
for lev in levels[1:]:
    for v in lev:
        if v not in MATCH:
            w = children(v)[0 if v[1][-1] == 1 else 1]   # one of the two neighbours farther out
            MATCH[v], MATCH[w] = w, v
assert all(MATCH[MATCH[v]] == v for v in VERTS)
assert all(sum(MATCH[v] == w for w in children(v)) + (v[1] != () and MATCH[v] == (v[0], v[1][:-1]))
           + (v[1] == () and MATCH[v] == (1 - v[0], ())) == 1 for v in VERTS)


def node(v):
    return tuple(sorted((v, MATCH[v])))


# the quotient, as a rooted tree
KIDS = {}
seen = {node(ROOT[0])}
queue = [node(ROOT[0])]
shown = {node(v) for v in VERTS}
while queue:
    q = queue.pop(0)
    out = []
    for v in q:
        for w in children(v):
            if len(w[1]) <= DEPTH and node(w) != q and node(w) not in seen:
                seen.add(node(w))
                out.append(node(w))
    KIDS[q] = out
    queue += out
assert seen == shown and len(KIDS[node(ROOT[0])]) == 4
assert all(len(KIDS[q]) == 3 for q in KIDS if q != node(ROOT[0]) and max(len(v[1]) for v in q) < DEPTH)


# the ball of radius 2 around the large vertex, with half of each edge that leaves it
POS, STUBS, INNER = {}, [], []


def layout(q, lo, hi, depth):
    t = math.radians((lo + hi) / 2)
    r = [0, 1.9, 3.8][depth]
    POS[q] = (r * math.cos(t), r * math.sin(t))
    n = 4 if depth == 0 else 3
    parts = [(lo + (hi - lo) * i / n, lo + (hi - lo) * (i + 1) / n) for i in range(n)]
    if depth == 2:
        STUBS.extend((POS[q], (5 * math.cos(math.radians((u + v) / 2)), 5 * math.sin(math.radians((u + v) / 2))))
                     for u, v in parts)
        return
    assert len(KIDS[q]) == n
    for k, (u, v) in zip(KIDS[q], parts):
        INNER.append((q, k))
        layout(k, u, v, depth + 1)


layout(node(ROOT[0]), 0, 360, 0)
assert len(POS) == 1 + 4 + 12 and len(INNER) == 16 and len(STUBS) == 36
ALT = ("Two trees. In the left tree three edges meet at each vertex, and one of the three is a thick coloured line. "
       "In the right tree four edges meet at each inner vertex. The two ends of the thick edge in the middle of the "
       "left tree are large dots, and so is the vertex in the middle of the right tree.")


@figure("g17-qiso-trees", size=(FULL, 2.75), panels=2, share=False, alt=ALT)
def trees(a, b):
    # the ends of the central edge are large, all other vertices small and grey
    a.view(-5.1, 5.1, -5.1, 5.1)
    b.view(-5.1, 5.1, -5.1, 5.1)
    for v in VERTS:
        p = place(v)
        up = (v[0], v[1][:-1]) if v[1] else (1 - v[0], ())
        if v[1] or v[0] == 0:
            thick = MATCH[v] == up
            a.path([p, place(up)], color="accent" if thick else "ink", width=2.2 if thick else 0.6)
        if len(v[1]) == DEPTH:
            for w in children(v):
                e = place(w)
                s = 5.0 / math.hypot(*e)
                q = (e[0] * s, e[1] * s)
                thick = MATCH[v] == w
                a.path([p, q], color="accent" if thick else "ink", width=2.2 if thick else 0.6)
        a.point(p, color="muted" if v[1] else "ink", r=1.4 if v[1] else 2.8)
    for p, q in [(POS[u], POS[v]) for u, v in INNER] + STUBS:
        b.path([p, q], color="ink", width=0.6)
    for i, p in enumerate(POS.values()):
        b.point(p, color="muted" if i else "ink", r=1.4 if i else 2.8)
