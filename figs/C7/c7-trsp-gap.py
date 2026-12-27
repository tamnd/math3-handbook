"""C7, Chapter 12, fig:trsp-gap. The graph with three paths of three edges: relaxation 12, best closed walk 14.

The program checks x on all cuts, the lower bound 12 from the 12 vertices, the closed walk with 14 steps, and by
dynamic programming over all sets that no tour in the metric closure is shorter than 14."""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

K = 3
AT = {(0, 0): (0.0, 2.2), (1, 0): (0.95, 1.1), (2, 0): (0.0, 0.0)}
for i, (x, y) in list({i: p for (i, _), p in AT.items()}.items()):
    for j in range(1, K + 1):
        AT[i, j] = (x + (7.6 - 2 * x) * j / K, y)
V = sorted(AT)
PATHS = [((i, j), (i, j + 1)) for i in range(3) for j in range(K)]
SIDES = [((a, j), (b, j)) for j in (0, K) for a, b in ((0, 1), (1, 2), (0, 2))]
X = {e: Q(1) for e in PATHS} | {e: Q(1, 2) for e in SIDES}
assert len(V) == 12 == sum(X.values())
NUM = {v: i for i, v in enumerate(V)}
assert min(sum(x for (u, v), x in X.items() if (m >> NUM[u] & 1) != (m >> NUM[v] & 1)) for m in range(1, 2 ** 11)) == 2

D = [[0 if u == v else 1 if (u, v) in X or (v, u) in X else 99 for v in V] for u in V]
for k in range(12):
    for u in range(12):
        for v in range(12):
            D[u][v] = min(D[u][v], D[u][k] + D[k][v])
best = {(1, 0): 0}
for m in range(1, 2 ** 12, 2):
    for u in range(12):
        if (m, u) in best:
            for v in range(12):
                if not m >> v & 1:
                    key = (m | 1 << v, v)
                    best[key] = min(best.get(key, 99), best[m, u] + D[u][v])
assert min(best[2 ** 12 - 1, u] + D[u][0] for u in range(1, 12)) == 14

WALK = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (1, 2), (1, 3), (2, 3), (2, 2), (2, 1), (2, 0), (1, 0), (1, 1), (1, 0),
        (0, 0)]
used = {e: 0 for e in X}
for u, v in zip(WALK, WALK[1:]):
    used[(u, v) if (u, v) in X else (v, u)] += 1
assert set(WALK) == set(V) and sum(used.values()) == 14
TWICE, NEVER = [e for e in X if used[e] == 2], [e for e in X if used[e] == 0]
assert len(TWICE) == 2 and [e for e in NEVER if e in PATHS] == [((1, 1), (1, 2))]
assert all(e[0][0] == 1 == e[1][0] for e in TWICE) and max(used.values()) == 2

ALT = ("A graph with a triangle on the left, a triangle on the right, and three horizontal paths with three edges each "
       "between them, drawn twice. (a) The nine edges of the paths are thick with the value 1, and the six edges of the "
       "triangles are dashed with the value 1/2. (b) The upper and the lower path are thick. In the middle path the "
       "first and the third edge are pairs of parallel lines, and the edge between them is thin. In each triangle the "
       "two edges at the middle path are thick, and the third one is thin.")
NAME = {(0, 0): ("a_1", "above"), (1, 0): ("a_2", "above right"), (2, 0): ("a_3", "below"), (0, K): ("b_1", "above"),
        (1, K): ("b_2", "above left"), (2, K): ("b_3", "below")}


@figure("c7-trsp-gap", size=(FULL, 1.65), panels=2, alt=ALT)
def gap(a, b):
    for e, x in X.items():
        p, q = AT[e[0]], AT[e[1]]
        a.segment(p, q, color="accent" if x == 1 else "second", width=1.9 if x == 1 else 1.2,
                  dash="solid" if x == 1 else "dashed")
        if e in NEVER:
            b.segment(p, q, color="muted", width=0.4)
        elif e in TWICE:
            for h in (-0.09, 0.09):
                b.segment((p[0], p[1] + h), (q[0], q[1] + h), color="accent", width=1.6)
        else:
            b.segment(p, q, color="accent", width=1.9)
    for c, name in ((a, "the relaxation, 12"), (b, "a closed walk, 14")):
        for v, p in AT.items():
            tag, pos = NAME.get(v, (None, "auto"))
            c.point(p, tag, pos=pos, r=2.0, size="footnotesize")
        c.caption = name
