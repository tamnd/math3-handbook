"""D12, Chapter 7, fig:grd-boruvka. Borůvka's algorithm on a graph with twelve vertices.

Twelve vertices on a 3 by 4 grid and 23 edges with distinct weights. The program runs alg:grd-boruvka: in each
phase every component adds its lightest outgoing edge. It checks that the result is the tree that Kruskal's
algorithm finds, that there are 3 phases, and that each phase at least halves the number of components. The edges
are drawn in the colour of the phase that added them; the other edges are light and dashed.
"""

from mhb.figlib import FULL, figure, style

POS = {r * 4 + k: (k * 1.6, -r * 1.1) for r in range(3) for k in range(4)}
E = [(0, 1, 14), (1, 2, 19), (2, 3, 20), (4, 5, 4), (5, 6, 22), (6, 7, 9), (8, 9, 1), (9, 10, 12),
     (10, 11, 5), (0, 4, 8), (1, 5, 2), (2, 6, 3), (3, 7, 13), (4, 8, 10), (5, 9, 11), (6, 10, 16), (7, 11, 6),
     (0, 5, 7), (1, 6, 17), (2, 7, 21), (4, 9, 23), (5, 10, 18), (6, 11, 15)]
N = 12
assert len({w for _, _, w in E}) == len(E)


def find(p, x):
    while p[x] != x:
        x = p[x]
    return x


def boruvka():
    p, phase, comps, sizes = list(range(N)), {}, N, [N]
    k = 0
    while comps > 1:
        k += 1
        best = {}
        for u, v, w in E:
            a, b = find(p, u), find(p, v)
            if a != b:
                for r in (a, b):
                    if r not in best or w < best[r][2]:
                        best[r] = (u, v, w)
        for u, v, w in best.values():
            a, b = find(p, u), find(p, v)
            if a != b:
                p[a] = b
                phase[(u, v, w)] = k
                comps -= 1
        sizes.append(comps)
    return phase, sizes


def kruskal():
    p, out = list(range(N)), set()
    for u, v, w in sorted(E, key=lambda e: e[2]):
        a, b = find(p, u), find(p, v)
        if a != b:
            p[a] = b
            out.add((u, v, w))
    return out


PHASE, SIZES = boruvka()
assert set(PHASE) == kruskal() and len(PHASE) == N - 1
assert SIZES == [12, 4, 2, 1], SIZES
assert all(2 * b <= a for a, b in zip(SIZES, SIZES[1:]))
COL = {1: "series1", 2: "series2", 3: "series3"}
TOTAL = sum(w for _, _, w in PHASE)

ALT = ("Twelve vertices in three rows of four, joined by 23 edges with the weights 1 to 23. The edges that phase 1 "
       "adds are in the first colour: " + ", ".join(str(w) for (_, _, w), k in sorted(PHASE.items(), key=lambda t: t[0][2]) if k == 1) +
       ". Phase 2 adds the edges " + ", ".join(str(w) for (_, _, w), k in PHASE.items() if k == 2) +
       ", and phase 3 adds the edge " + ", ".join(str(w) for (_, _, w), k in PHASE.items() if k == 3) +
       f". The tree has weight {TOTAL}; the other edges are light and dashed.")


@figure("d12-grd-boruvka", size=(FULL, 2.3), alt=ALT)
def boruvka_fig(c):
    for e in E:
        u, v, w = e
        p, q = POS[u], POS[v]
        k = PHASE.get(e)
        if k:
            c.segment(p, q, color=COL[k], width=style.CURVE + 0.4)
        else:
            c.segment(p, q, color="light", width=style.CTRL, dash="dashed")
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if p[1] != q[1] and p[0] != q[0]:
            mid = (p[0] + 0.62 * (q[0] - p[0]), p[1] + 0.62 * (q[1] - p[1]))
        c.label(mid, str(w), pos="center", size="scriptsize", color=COL[k] if k else "muted", halo=True)
    for v, p in POS.items():
        c.point(p, r=2.2)
    for k, word in COL.items():
        c.segment((6.0, -0.2 - 0.45 * k), (6.5, -0.2 - 0.45 * k), color=word, width=style.CURVE + 0.4)
        c.text((6.6, -0.2 - 0.45 * k), f"phase {k}", pos="right", size="footnotesize")
