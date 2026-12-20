"""G5, Chapter 5, fig:cw-triangulation. The torus with 7 vertices, 21 edges and 14 triangles.

The map L(x, y) = x + 2 y modulo 7 sends the triangles of the lattice Z^2, cut by the diagonals of slope 1, onto the
triangles {i, i + 1, i + 3} and {i, i + 2, i + 3}. Its kernel has the basis u = (1, 3), v = (-2, 1), with det 7, so the
square spanned by u and v is the torus a b a^{-1} b^{-1}. The program maps the lattice by (s, t) = ((x + 2y)/7,
(-3x + y)/7), which sends u and v to the unit vectors, clips the edges to the unit square, and labels the vertices.
It checks that there are 7 vertices, 21 edges and 14 triangles, that each pair of vertices is an edge, that each edge
lies on 2 triangles, and that the link of each vertex is one cycle of length 6.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

TRI = {frozenset({i, (i + 1) % 7, (i + 3) % 7}) for i in range(7)} | {frozenset({i, (i + 2) % 7, (i + 3) % 7})
                                                                   for i in range(7)}
EDG = {frozenset(p) for t in TRI for p in itertools.combinations(sorted(t), 2)}
assert (len(TRI), len(EDG)) == (14, 21) and 7 - 21 + 14 == 0
assert EDG == {frozenset(p) for p in itertools.combinations(range(7), 2)}
for e in EDG:
    assert sum(1 for t in TRI if e <= t) == 2
for v in range(7):
    link = [t - {v} for t in TRI if v in t]
    assert len(link) == 6
    nbr = {}
    for s in link:
        x, y = tuple(s)
        nbr.setdefault(x, []).append(y)
        nbr.setdefault(y, []).append(x)
    assert all(len(n) == 2 for n in nbr.values())
    seen, cur, prev = {next(iter(nbr))}, next(iter(nbr)), None
    while True:
        nxt = [w for w in nbr[cur] if w != prev][0]
        if nxt in seen:
            break
        seen.add(nxt)
        prev, cur = cur, nxt
    assert len(seen) == 6


def L(x, y):
    return (x + 2 * y) % 7


for x, y in itertools.product(range(-3, 4), repeat=2):
    assert frozenset({L(x, y), L(x + 1, y), L(x + 1, y + 1)}) in TRI
    assert frozenset({L(x, y), L(x, y + 1), L(x + 1, y + 1)}) in TRI


def T(x, y):
    return np.array([(x + 2 * y) / 7, (-3 * x + y) / 7])


def clip(p, q):
    """Liang-Barsky clipping of the segment pq to the unit square."""
    d = q - p
    t0, t1 = 0.0, 1.0
    for pk, qk in ((-d[0], p[0]), (d[0], 1 - p[0]), (-d[1], p[1]), (d[1], 1 - p[1])):
        if abs(pk) < 1e-12:
            if qk < 0:
                return None
            continue
        r = qk / pk
        if pk < 0:
            t0 = max(t0, r)
        else:
            t1 = min(t1, r)
    if t1 - t0 < 1e-9:
        return None
    return p + t0 * d, p + t1 * d


VERTS = {i: np.array([i / 7, (4 * i % 7) / 7]) for i in range(7)}
for i, (s, t) in VERTS.items():
    assert L(i, 0) == i and abs(T(i, 0)[1] % 1 - t) < 1e-12

ALT = ("A square whose bottom and top sides carry the arrow a and whose left and right sides carry the arrow b. "
       "Seven dots labelled zero to six lie in it, with zero at the four corners, and straight edges cut the square "
       "into triangles; edges that leave the square come back on the opposite side.")


@figure("g5-cw-triangulation", size=(FULL * 0.6, 2.7), alt=ALT)
def plot(c):
    S = 3.0
    sq = [(0, 0), (S, 0), (S, S), (0, S)]
    c.region(sq, color="accent")
    segs = set()
    for x, y in itertools.product(range(-6, 9), repeat=2):
        for dx, dy in ((1, 0), (0, 1), (1, 1)):
            r = clip(T(x, y), T(x + dx, y + dy))
            if r is not None:
                key = tuple(np.round(np.concatenate(r) * 1e6).astype(int))
                key2 = tuple(np.round(np.concatenate(r[::-1]) * 1e6).astype(int))
                if key not in segs and key2 not in segs:
                    segs.add(key)
                    c.segment(S * r[0], S * r[1], color="ink", width=0.5)
    c.polygon(sq, color="ink", width=0.9)
    for p, q, x, pos in (((0, 0), (S, 0), "a", "below"), ((0, S), (S, S), "a", "above"),
                         ((0, 0), (0, S), "b", "left"), ((S, 0), (S, S), "b", "right")):
        p, q = np.array(p, float), np.array(q, float)
        c.arrow(p + 0.44 * (q - p), p + 0.56 * (q - p), width=1.0)
        c.label((p + q) / 2, x, pos=pos, size="footnotesize")
    for i, v in VERTS.items():
        if i:
            c.point(S * v, str(i), pos="auto", r=2.0, color="accent", lcolor="ink", size="scriptsize")
    for p, pos in (((0, 0), "below left"), ((S, 0), "below right"), ((S, S), "above right"), ((0, S), "above left")):
        c.point(p, "0", pos=pos, r=2.0, color="accent", lcolor="ink", size="scriptsize")
