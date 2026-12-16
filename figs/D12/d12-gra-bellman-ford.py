"""D12, Chapter 6, fig:gra-bellman-ford. The estimates of the Bellman-Ford algorithm after each pass.

The graph has the source s and the arcs sa 4, sb 5, ac 3, ad 6, ba -3, cd -1, db 2. The program runs alg:gra-bellman-ford
with the lists of s, a, b, c, d relaxed in this order, records D after each pass, and checks the passes stated in the
text: pass 1 gives a 2, b 5, c 7, d 6, pass 2 lowers c to 5 and d to 4, and pass 3 changes nothing. It checks the last
column against the least weight of all paths from s, found by trying every path, and checks the tree of parents
sb, ba, ac, cd and the weight 1 of the cycle b, a, c, d, b.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

V = "sabcd"
W = {("s", "a"): 4, ("s", "b"): 5, ("a", "c"): 3, ("a", "d"): 6, ("b", "a"): -3, ("c", "d"): -1, ("d", "b"): 2}
INF = math.inf


def bellman_ford():
    D, P, cols = {v: INF for v in V}, {}, []
    D["s"] = 0
    cols.append(dict(D))
    for _ in V:
        changed = False
        for u in V:
            if D[u] == INF:
                continue
            for (x, v), w in W.items():
                if x == u and D[u] + w < D[v]:
                    D[v], P[v], changed = D[u] + w, u, True
        cols.append(dict(D))
        if not changed:
            return cols, P
    raise AssertionError("negative cycle")


def least_path(t):
    best = INF
    for k in range(len(V)):
        for mid in permutations([v for v in V if v not in "s" + t], k):
            p = ("s",) + mid + (t,)
            if all(e in W for e in zip(p, p[1:])):
                best = min(best, sum(W[e] for e in zip(p, p[1:])))
    return best


COLS, PARENT = bellman_ford()
assert len(COLS) == 4
assert [COLS[1][v] for v in "abcd"] == [2, 5, 7, 6] and [COLS[2][v] for v in "abcd"] == [2, 5, 5, 4]
assert COLS[3] == COLS[2]
assert all(COLS[-1][v] == least_path(v) for v in "abcd")
TREE = {(PARENT[v], v) for v in PARENT}
assert TREE == {("s", "b"), ("b", "a"), ("a", "c"), ("c", "d")}
assert W[("b", "a")] + W[("a", "c")] + W[("c", "d")] + W[("d", "b")] == 1

ALT = ("Left: a graph with the vertices s, a, b, c, d. Arrows: s to a with weight 4, s to b 5, a to c 3, a to d 6, b "
       "to a -3, c to d -1 and d to b 2. The arrows s to b, b to a, a to c and c to d are in the accent colour. Right: a "
       "table with a row for each vertex and the columns start, pass 1, pass 2, pass 3. Start: s 0 and the others "
       "infinity. Pass 1: 0, 2, 5, 7, 6, all four new values shaded. Pass 2: 0, 2, 5, 5, 4, with c and d shaded. Pass 3 "
       "is the same as pass 2, with nothing shaded.")

R = 0.21
POS = {"s": (0, 0), "a": (1.4, 0.8), "b": (1.4, -0.8), "c": (2.8, 0.8), "d": (2.8, -0.8)}
WPOS = {("s", "a"): "above left", ("s", "b"): "below left", ("a", "c"): "above", ("a", "d"): "above right",
        ("b", "a"): "left", ("c", "d"): "right", ("d", "b"): "below"}
X0, CW, RH = 3.7, 0.7, 0.36


def shorten(p, q):
    (x0, y0), (x1, y1) = p, q
    k = (R + 0.04) / math.dist(p, q)
    return (x0 + k * (x1 - x0), y0 + k * (y1 - y0)), (x1 - k * (x1 - x0), y1 - k * (y1 - y0))


def show(x):
    return r"\infty" if x == INF else str(x)


@figure("d12-gra-bellman-ford", size=(FULL * 0.95, 1.75), alt=ALT)
def bellman(c):
    for (u, v), w in W.items():
        p, q = shorten(POS[u], POS[v])
        tree = (u, v) in TREE
        c.arrow(p, q, color="accent" if tree else "ink", width=style.CURVE if tree else style.CTRL)
        mid = ((POS[u][0] + POS[v][0]) / 2, (POS[u][1] + POS[v][1]) / 2)
        if (u, v) == ("a", "d"):
            mid = (POS[u][0] + 0.3 * (POS[v][0] - POS[u][0]), POS[u][1] + 0.3 * (POS[v][1] - POS[u][1]))
        c.label(mid, str(w), pos=WPOS[(u, v)], size="scriptsize", gap=2.5)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, v, pos="center", size="footnotesize")
    top = 1.0
    heads = [r"\text{start}", r"\text{pass } 1", r"\text{pass } 2", r"\text{pass } 3"]
    for j, h in enumerate(heads):
        c.label((X0 + (j + 1.5) * CW, top), h, pos="center", size="scriptsize")
    for i, v in enumerate(V):
        y = top - (i + 1) * RH
        c.label((X0 + 0.5 * CW, y), v, pos="center", size="footnotesize")
        for j, col in enumerate(COLS):
            x = X0 + (j + 1.5) * CW
            changed = j > 0 and col[v] != COLS[j - 1][v]
            c.rounded_rect(x - CW / 2, y - RH / 2, x + CW / 2, y + RH / 2, 0.02, color="muted", width=style.CONSTR,
                           fill=tint("accent", 0.75) if changed else "white")
            c.label((x, y), show(col[v]), pos="center", size="footnotesize")
