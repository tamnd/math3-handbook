"""G5, Chapter 4, fig:covr-folding. Stallings folding for the subgroup <a^2, b, a b a^{-1}> of F_2.

The petal graph has the base vertex 0, the petal 0 -> 1 -> 0 for a^2 (both arrows labelled a), a loop at 0 labelled
b, and the petal 0 -> 2 -> 3 -> 0 for a b a^{-1}, whose arrows are 0 -> 2 (a), 2 -> 3 (b) and 0 -> 3 (a, read
backward). (a) The petal graph. (b) The graph after the first fold, which glues the arrows a from 0 to 1 and from 0
to 2, so 2 = 1. (c) The graph after the second fold, which glues the arrows a from 0 to 3 and from 0 to 1, so 3 = 1.
Arrows labelled a are solid and arrows labelled b are dashed. The program runs the folding on the petal graph, checks
that the two folds give the graphs drawn in (b) and (c), that no fold is left after the second, and that in (c) each
vertex starts and ends one arrow of each label, so the result is a 2-sheeted covering graph.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PETAL = [(0, 1, "a"), (1, 0, "a"), (0, 0, "b"), (0, 2, "a"), (2, 3, "b"), (0, 3, "a")]


def fold_once(edges):
    """Glue the first two arrows with one label that start (or end) at one vertex; return the new arrows or None."""
    for i, (u1, v1, x1) in enumerate(edges):
        for j in range(i + 1, len(edges)):
            u2, v2, x2 = edges[j]
            if x1 != x2:
                continue
            if u1 == u2 and v1 != v2:
                keep, gone = min(v1, v2), max(v1, v2)
            elif v1 == v2 and u1 != u2:
                keep, gone = min(u1, u2), max(u1, u2)
            elif (u1, v1) == (u2, v2):
                return edges[:j] + edges[j + 1:]
            else:
                continue
            new = [(keep if u == gone else u, keep if v == gone else v, x) for u, v, x in edges]
            out = []
            for e in new:            # the two glued arrows are now equal: keep one
                if e in out and e == (keep if u1 == gone else u1, keep if v1 == gone else v1, x1):
                    continue
                out.append(e)
            return out
    return None


STAGES = [PETAL]
while True:
    nxt = fold_once(STAGES[-1])
    if nxt is None:
        break
    STAGES.append(nxt)
assert len(STAGES) == 3
assert sorted(STAGES[1]) == sorted([(0, 1, "a"), (1, 0, "a"), (0, 0, "b"), (1, 3, "b"), (0, 3, "a")])
assert sorted(STAGES[2]) == sorted([(0, 1, "a"), (1, 0, "a"), (0, 0, "b"), (1, 1, "b")])
for v in (0, 1):
    for x in "ab":
        assert sum(1 for e in STAGES[2] if e[0] == v and e[2] == x) == 1
        assert sum(1 for e in STAGES[2] if e[1] == v and e[2] == x) == 1

POS = {0: np.array([0.0, 0.0]), 1: np.array([-1.3, 0.0]), 2: np.array([0.95, 0.6]), 3: np.array([0.95, -0.6])}
LOOP_DIR = {0: 90, 1: 180}
R_V = 0.1

ALT = ("Three labelled graphs, solid arrows a and dashed arrows b. First: a filled base vertex 0 with a dashed loop, "
       "two solid arrows between 0 and a vertex 1 on the left, and a triangle on the right: solid arrows from 0 to "
       "vertices 2 and 3 and a dashed arrow from 2 to 3. Second: the vertex 2 is glued to 1, so the dashed arrow runs "
       "from 1 to 3. Third: the vertex 3 is glued to 1 as well; two vertices remain, joined by two solid arrows, with "
       "a dashed loop at each.")


def bez(p, c, q, n=40):
    s = np.linspace(0, 1, n)[:, None]
    return (1 - s) ** 2 * p + 2 * s * (1 - s) * c + s ** 2 * q


def draw(cv, edges):
    pair_count = {}
    for u, v, x in edges:
        dash = "solid" if x == "a" else "dashed"
        if u == v:
            ang = math.radians(LOOP_DIR[u])
            cc = POS[u] + 0.22 * np.array([math.cos(ang), math.sin(ang)])
            a0 = ang + math.pi + 0.55
            pts = [cc + 0.17 * np.array([math.cos(a0 + t), math.sin(a0 + t)])
                   for t in np.linspace(0, 2 * math.pi - 1.1, 40)]
            cv.path(pts, color="ink", width=0.8, dash=dash, arrow="->")
            continue
        key = (min(u, v), max(u, v))
        k = pair_count.get(key, 0)
        pair_count[key] = k + 1
        lo, hi = POS[key[0]], POS[key[1]]
        nrm = np.array([-(hi - lo)[1], (hi - lo)[0]]) / np.linalg.norm(hi - lo)
        bend = (0.0 if (u, v) in ((2, 3), (0, 2), (0, 3)) else 0.22, -0.22)[k]
        if (u, v) == (1, 3):
            bend = -0.55
        pts = bez(POS[u], (lo + hi) / 2 + bend * nrm, POS[v])
        keep = [p for p in pts if np.linalg.norm(p - POS[u]) > R_V and np.linalg.norm(p - POS[v]) > R_V]
        cv.path(keep, color="ink", width=0.8, dash=dash, arrow="->")
    verts = sorted({u for e in edges for u in e[:2]})
    for w in verts:
        cv.point(POS[w], r=2.0, hollow=w != 0)
        lab = {0: "below", 1: "below", 2: "above", 3: "below"}[w]
        cv.label(POS[w], str(w), pos=lab, size="footnotesize", gap=4.0)


@figure("g5-covr-folding", size=(FULL, 1.45), panels=3, alt=ALT)
def plot(a, b, c):
    for cv, edges in zip((a, b, c), STAGES):
        draw(cv, edges)
        cv.view(-1.75, 1.25, -0.95, 0.75)
