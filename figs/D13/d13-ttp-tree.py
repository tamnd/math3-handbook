"""D13, Chapter 11, fig:ttp-tree. The tree of deletions and contractions for G = K4 without the edge 14, with the edges
a = 12, b = 13, c = 23, d = 24, e = 34: first the edge c, then the edge a in both branches. Checked below by brute
force: the four leaves have 1, 3, 2, 2 spanning trees and the chromatic polynomials t(t-1)^3, t(t-1)(t-2), t(t-1)^2
and 0 (for t = 0, ..., 5), and G itself has 8 spanning trees and P(G, t) = t(t-1)(t-2)^2."""

import math
from itertools import combinations, product

from mhb.figlib import figure

G = {"vertices": [1, 2, 3, 4], "edges": {"a": (1, 2), "b": (1, 3), "c": (2, 3), "d": (2, 4), "e": (3, 4)}}


def delete(H, f):
    return {"vertices": H["vertices"], "edges": {k: v for k, v in H["edges"].items() if k != f}}


def contract(H, f):
    u, v = H["edges"][f]
    m = lambda w: u if w == v else w
    return {"vertices": [w for w in H["vertices"] if w != v],
            "edges": {k: (m(x), m(y)) for k, (x, y) in H["edges"].items() if k != f}}


def rank(H, A):
    comp = {w: w for w in H["vertices"]}

    def find(w):
        while comp[w] != w:
            w = comp[w]
        return w
    r = 0
    for k in A:
        x, y = find(H["edges"][k][0]), find(H["edges"][k][1])
        if x != y:
            comp[x] = y
            r += 1
    return r


def trees(H):
    n = len(H["vertices"]) - 1
    return sum(1 for A in combinations(H["edges"], n) if rank(H, A) == n)


def colorings(H, t):
    vs = H["vertices"]
    return sum(1 for col in product(range(t), repeat=len(vs))
               if all(col[vs.index(x)] != col[vs.index(y)] for x, y in H["edges"].values()))


L1, R1 = delete(G, "c"), contract(G, "c")
LEAVES = [delete(L1, "a"), contract(L1, "a"), delete(R1, "a"), contract(R1, "a")]
assert [trees(H) for H in LEAVES] == [1, 3, 2, 2] and trees(G) == 8
POLY = [lambda t: t * (t - 1) ** 3, lambda t: t * (t - 1) * (t - 2), lambda t: t * (t - 1) ** 2, lambda t: 0]
for H, P in zip(LEAVES, POLY):
    assert all(colorings(H, t) == P(t) for t in range(6))
assert all(colorings(G, t) == t * (t - 1) * (t - 2) ** 2 for t in range(6))
TEXT = [r"\tau = 1,\ P = t(t-1)^3", r"\tau = 3,\ P = t(t-1)(t-2)", r"\tau = 2,\ P = t(t-1)^2", r"\tau = 2,\ P = 0"]

# a drawing of the vertices of K4 without 14: 1 lower left, 2 lower right, 3 upper left, 4 upper right
POS = {1: (0.0, 0.0), 2: (0.6, 0.0), 3: (0.0, 0.6), 4: (0.6, 0.6)}


def draw(c, H, merged, origin):
    ox, oy = origin
    pos = {}
    for w in H["vertices"]:
        pts = [POS[u] for u in merged[w]]
        pos[w] = (ox + sum(p[0] for p in pts) / len(pts), oy + sum(p[1] for p in pts) / len(pts))
    seen = {}
    for k in sorted(H["edges"]):
        x, y = H["edges"][k]
        if x == y:
            p = pos[x]
            c.circle((p[0] - 0.12, p[1] + 0.12), 0.12, color="ink", width=0.9)
            c.label((p[0] - 0.27, p[1] + 0.27), k, pos="center", size="scriptsize", color="accent")
            continue
        key = tuple(sorted((x, y)))
        i = seen.get(key, 0)
        seen[key] = i + 1
        p, q = pos[x], pos[y]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        ln = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / ln, dx / ln
        par = sum(1 for kk, (u, v) in H["edges"].items() if tuple(sorted((u, v))) == key)
        off = 0.0 if par == 1 else (0.09 if i == 0 else -0.09)
        mid = (mx + off * nx, my + off * ny)
        c.path([p, mid, q], color="ink", width=0.9, smooth=par > 1)
        s = 1 if off >= 0 else -1
        c.label((mx + (off + s * 0.1) * nx, my + (off + s * 0.1) * ny), k, pos="center", size="scriptsize",
                color="accent")
    for w in H["vertices"]:
        c.point(pos[w], r=1.3)
    return pos


M_G = {1: [1], 2: [2], 3: [3], 4: [4]}
M_R1 = {1: [1], 2: [2, 3], 4: [4]}
M_LR = {1: [1, 2], 3: [3], 4: [4]}
M_RR = {1: [1, 2, 3], 4: [4]}
assert sorted(R1["vertices"]) == [1, 2, 4] and sorted(LEAVES[1]["vertices"]) == [1, 3, 4]
assert sorted(LEAVES[3]["vertices"]) == [1, 4]

ALT = ("A tree of small graphs with three levels. At the top is the graph G with the vertices 1, 2, 3, 4 and the edges "
       "a = 12, b = 13, c = 23, d = 24, e = 34. Two arrows go down: to the left, G with c deleted, a 4-cycle; to the "
       "right, G with c contracted, where a and b become parallel and d and e become parallel. From each of the two, "
       "two arrows go down for deleting and contracting a. The four leaves are a path with 1 spanning tree and "
       "P = t(t-1)^3; a triangle with 3 spanning trees and P = t(t-1)(t-2); a bridge b followed by the parallel "
       "edges d and e, with 2 spanning trees and P = t(t-1)^2; and a loop b at a vertex joined by d and e to a "
       "second vertex, with 2 spanning trees and P = 0.")


@figure("d13-ttp-tree", size=(5.3, 3.0), aspect="equal", alt=ALT)
def tree(c):
    top, mid, low = (3.0, 2.9), [(1.4, 1.55), (4.6, 1.55)], [(0.2, 0.2), (2.0, 0.2), (3.8, 0.2), (5.6, 0.2)]
    draw(c, G, M_G, top)
    draw(c, L1, M_G, mid[0])
    draw(c, R1, M_R1, mid[1])
    for H, m, o in zip(LEAVES, [M_G, M_LR, M_R1, M_RR], low):
        draw(c, H, m, o)
    for (x0, y0), (x1, y1), lab in [(top, mid[0], r"\setminus c"), (top, mid[1], "/ c"),
                                    (mid[0], low[0], r"\setminus a"), (mid[0], low[1], "/ a"),
                                    (mid[1], low[2], r"\setminus a"), (mid[1], low[3], "/ a")]:
        p = (x0 + 0.3, y0 - 0.12)
        q = (x1 + 0.3, y1 + 0.78)
        c.arrow(p, q, color="muted", width=0.6)
        dx, dy = q[0] - p[0], q[1] - p[1]
        nx, ny = (-dy, dx) if dx > 0 else (dy, -dx)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), lab, pos=math.degrees(math.atan2(ny, nx)), size="scriptsize")
    for (x, y), t in zip(low, TEXT):
        c.label((x + 0.3, y - 0.15), t, pos="below", size="scriptsize")
