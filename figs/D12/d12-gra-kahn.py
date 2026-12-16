"""D12, Chapter 6, fig:gra-kahn. Kahn's algorithm removing sources step by step.

The graph has the vertices a to f and the arcs ab, ad, bc, dc, de, cf, ef. The program runs alg:gra-kahn with a queue,
records the in-degrees of the remaining graph after 0, 1, 3 and 5 removals, and draws one panel for each: the sources
are shaded, each remaining vertex carries its in-degree, the removed vertices and their arcs are grey, and the output
so far is written below. It checks the output a, b, d, c, e, f, that every arc goes forward in it, and the count of
3 paths from a to f used in chk:gra-topological.
"""

import math
from collections import deque

from mhb.figlib import FULL, figure, style, tint

V = "abcdef"
ARCS = ["ab", "ad", "bc", "dc", "de", "cf", "ef"]
OUT = {v: [a[1] for a in ARCS if a[0] == v] for v in V}
SHOW = [0, 1, 3, 5]


def kahn():
    indeg = {v: sum(1 for a in ARCS if a[1] == v) for v in V}
    q, order, states = deque(v for v in V if indeg[v] == 0), [], []
    states.append((list(order), dict(indeg)))
    while q:
        u = q.popleft()
        order.append(u)
        for v in OUT[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
        states.append((list(order), dict(indeg)))
    return order, states


ORDER, STATES = kahn()
assert ORDER == list("abdcef")
assert all(ORDER.index(a[0]) < ORDER.index(a[1]) for a in ARCS)
PATHS = {"a": 1}
for u in ORDER:
    for v in OUT[u]:
        PATHS[v] = PATHS.get(v, 0) + PATHS.get(u, 0)
assert PATHS["f"] == 3

ALT = ("Four copies of a graph on the vertices a to f with the arcs a to b, a to d, b to c, d to c, d to e, c to f and "
       "e to f. In the first copy a is shaded as the only source, and the output is empty. In the second, a is grey, "
       "b and d are shaded, and the output is a. In the third, a, b and d are grey, c and e are shaded, and the output "
       "is a, b, d. In the last, only f is left and shaded, and the output is a, b, d, c, e. Small numbers beside the "
       "remaining vertices give their in-degrees.")

R, OX = 0.2, 3.5
POS = {"a": (0, 0), "b": (0.9, 0.6), "d": (0.9, -0.6), "c": (1.8, 0.6), "e": (1.8, -0.6), "f": (2.7, 0)}
DEG_AT = {"a": 90, "b": 90, "c": 90, "d": -90, "e": -90, "f": 90}


def shorten(p, q):
    (x0, y0), (x1, y1) = p, q
    L = math.dist(p, q)
    k = (R + 0.04) / L
    return (x0 + k * (x1 - x0), y0 + k * (y1 - y0)), (x1 - k * (x1 - x0), y1 - k * (y1 - y0))


@figure("d12-gra-kahn", size=(FULL, 1.55), alt=ALT)
def kahn_steps(c):
    for i, k in enumerate(SHOW):
        out, indeg = STATES[k]
        gone = set(out)

        def at(v):
            return (POS[v][0] + i * OX, POS[v][1])

        for a in ARCS:
            p, q = shorten(at(a[0]), at(a[1]))
            if a[0] in gone:
                c.arrow(p, q, color="muted", width=style.CONSTR)
            else:
                c.arrow(p, q, color="ink", width=style.CTRL)
        for v in V:
            if v in gone:
                c.circle(at(v), R, color="muted", width=style.CONSTR, fill="white")
                c.label(at(v), v, pos="center", size="footnotesize", color="muted")
            else:
                fill = tint("accent", 0.75) if indeg[v] == 0 else "white"
                c.circle(at(v), R, color="ink", width=style.CTRL, fill=fill)
                c.label(at(v), v, pos="center", size="footnotesize")
                c.label(at(v), str(indeg[v]), pos=DEG_AT[v], size="scriptsize", color="accent", gap=7)
        words = ", ".join(out) if out else r"\text{none}"
        c.label((i * OX + 1.35, -1.4), r"\text{output: }" + words, pos="center", size="footnotesize")
