"""G5, Chapter 4, fig:covr-figure-eight-covers. Six connected covering spaces of the figure eight as labelled graphs.

A pair (sigma, tau) of permutations of {1, ..., n} gives the graph with the vertices 1, ..., n, an arrow i -> sigma(i)
labelled a (solid) and an arrow i -> tau(i) labelled b (dashed) for each i. The top row draws the three pairs on two
points, ((1 2), 1), (1, (1 2)) and ((1 2), (1 2)); the bottom row draws the pairs ((1 2), (2 3)), ((1 2 3), 1) and
((1 2 3), (1 2)) on three points, placed as a flat triangle. An arrow from a vertex to itself is a small loop on the outer side of the vertex.
The program checks that each pair generates a transitive group, so the graph is connected; that each vertex starts
and ends one arrow of each label; that the three 2-sheeted graphs are all the connected ones on two points; and that
the three 3-sheeted pairs are not conjugate, so they give three different covering spaces.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure


def perm(cycles, n):
    p = list(range(n))
    for cyc in cycles:
        for i, x in enumerate(cyc):
            p[x - 1] = cyc[(i + 1) % len(cyc)] - 1
    return tuple(p)


PAIRS = [
    ((((1, 2),), ()), 2), (((), ((1, 2),)), 2), ((((1, 2),), ((1, 2),)), 2),
    ((((1, 2),), ((2, 3),)), 3), ((((1, 2, 3),), ()), 3), ((((1, 2, 3),), ((1, 2),)), 3),
]
GRAPHS = [(perm(s, n), perm(t, n), n) for (s, t), n in PAIRS]


def transitive(s, t, n):
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j in (s[i], t[i], s.index(i), t.index(i)):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == n


def conj(s, t, g):
    gi = [g.index(i) for i in range(len(g))]
    return tuple(g[s[gi[i]]] for i in range(len(g))), tuple(g[t[gi[i]]] for i in range(len(g)))


for s, t, n in GRAPHS:
    assert transitive(s, t, n)
    assert sorted(s) == list(range(n)) and sorted(t) == list(range(n))
two = [(s, t) for s in itertools.permutations(range(2)) for t in itertools.permutations(range(2))
       if transitive(s, t, 2)]
assert sorted(two) == sorted((s, t) for s, t, n in GRAPHS if n == 2)
three = [(s, t) for s, t, n in GRAPHS if n == 3]
for (s1, t1), (s2, t2) in itertools.combinations(three, 2):
    assert all(conj(s1, t1, g) != (s2, t2) for g in itertools.permutations(range(3)))

ALT = ("Six small graphs in two rows. Top row: three graphs on two vertices 1 and 2; arrows labelled a are solid and "
       "arrows labelled b are dashed, and an arrow from a vertex to itself is a small loop. Bottom row: three graphs "
       "on three vertices 1, 2 and 3 placed as a triangle. In each graph the vertex 1 is filled and each vertex has "
       "one solid and one dashed arrow going out and one of each coming in.")

POS2 = [np.array([-0.75, 0.0]), np.array([0.75, 0.0])]
POS3 = [np.array([-0.8, -0.3]), np.array([0.0, 0.42]), np.array([0.8, -0.3])]
R_V = 0.09          # the radius at which arrows stop before a vertex


def bez(p, c, q, n=40):
    s = np.linspace(0, 1, n)[:, None]
    return (1 - s) ** 2 * p + 2 * s * (1 - s) * c + s ** 2 * q


def draw(cv, s, t, n):
    pos = POS2 if n == 2 else POS3
    centre = sum(pos) / n
    arrows = [(i, s[i], "solid") for i in range(n)] + [(i, t[i], "dashed") for i in range(n)]
    pair_count, loop_count = {}, {}
    for u, v, dash in arrows:
        if u == v:
            k = loop_count.get(u, 0)
            loop_count[u] = k + 1
            out = pos[u] - centre
            ang = math.atan2(out[1], out[0]) + math.radians((0, 50, -50)[k])
            d = np.array([math.cos(ang), math.sin(ang)])
            cc = pos[u] + 0.2 * d
            a0 = ang + math.pi + 0.55
            pts = [cc + 0.15 * np.array([math.cos(a0 + x), math.sin(a0 + x)]) for x in np.linspace(0, 2 * math.pi - 1.1, 40)]
            cv.path(pts, color="ink", width=0.8, dash=dash, arrow="->")
            continue
        key = (min(u, v), max(u, v))
        k = pair_count.get(key, 0)
        pair_count[key] = k + 1
        lo, hi = pos[key[0]], pos[key[1]]
        nrm = np.array([-(hi - lo)[1], (hi - lo)[0]]) / np.linalg.norm(hi - lo)
        bend = (0.2, -0.2, 0.48, -0.48)[k]
        ctrl = (lo + hi) / 2 + bend * nrm
        pts = bez(pos[u], ctrl, pos[v])
        keep = [p for p in pts if np.linalg.norm(p - pos[u]) > R_V and np.linalg.norm(p - pos[v]) > R_V]
        cv.path(keep, color="ink", width=0.8, dash=dash, arrow="->")
    for i in range(n):
        cv.point(pos[i], r=2.0, hollow=i != 0)
        lab = -90 if n == 2 else (300, 0 if 1 in (s[1], t[1]) else 90, 245)[i]
        cv.label(pos[i], str(i + 1), pos=lab, size="footnotesize", gap=4.0, halo=True)


@figure("g5-covr-figure-eight-covers", size=(FULL, 2.9), panels=6, cols=3, alt=ALT)
def plot(*cs):
    for cv, (s, t, n) in zip(cs, GRAPHS):
        draw(cv, s, t, n)
