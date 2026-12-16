"""D12, Chapter 9, fig:flw-matching. A bipartite graph, its network and a maximum matching.

The left side has the vertices u1 to u5 and the right side v1 to v5. The program builds the network with an arc of
capacity 1 from s to each ui, from each ui to its neighbours vj, and from each vj to t. It finds a maximum flow by
shortest augmenting paths, reads the matching off the arcs with flow 1, and checks that it has 4 edges, that no set of
edges larger than 4 is a matching (by all subsets of the 9 edges), and that the set {u2, u4} has the one neighbour
v1, so no matching covers all of the left side.
"""

import itertools
import math
from collections import deque

from mhb.figlib import FULL, figure, style

ADJ = {1: [1, 2], 2: [1], 3: [2, 3, 4], 4: [1], 5: [4, 5]}
EDGES = [(u, v) for u in ADJ for v in ADJ[u]]
assert len(EDGES) == 9


def maxflow():
    cap = {}
    for u in ADJ:
        cap[("s", f"u{u}")] = 1
    for v in range(1, 6):
        cap[(f"v{v}", "t")] = 1
    for u, v in EDGES:
        cap[(f"u{u}", f"v{v}")] = 1
    nodes = ["s", "t"] + [f"u{i}" for i in range(1, 6)] + [f"v{i}" for i in range(1, 6)]
    f = {}

    def res(a, b):
        return cap.get((a, b), 0) - f.get((a, b), 0) + f.get((b, a), 0)

    while True:
        par, q = {"s": None}, deque(["s"])
        while q:
            a = q.popleft()
            for b in nodes:
                if b not in par and res(a, b) > 0:
                    par[b] = a
                    q.append(b)
        if "t" not in par:
            return f
        b = "t"
        while par[b] is not None:
            a = par[b]
            back = min(1, f.get((b, a), 0))
            f[(b, a)] = f.get((b, a), 0) - back
            f[(a, b)] = f.get((a, b), 0) + 1 - back
            b = a


FLOW = maxflow()
MATCH = [(u, v) for u, v in EDGES if FLOW.get((f"u{u}", f"v{v}"), 0) == 1]
assert len(MATCH) == 4 and len({u for u, _ in MATCH}) == 4 and len({v for _, v in MATCH}) == 4


def is_matching(es):
    return len({u for u, _ in es}) == len(es) == len({v for _, v in es})


assert not any(is_matching(es) for es in itertools.combinations(EDGES, 5))
assert set(ADJ[2]) | set(ADJ[4]) == {1}

L = {u: (1.4, 1.6 - 0.8 * (u - 1)) for u in ADJ}
RR = {v: (3.4, 1.6 - 0.8 * (v - 1)) for v in range(1, 6)}
S, T = (0.0, 0.0), (4.8, 0.0)
R = 0.2

ALT = ("The source s on the left, five nodes u1 to u5 in a column, five nodes v1 to v5 in a second column, and the "
       "sink t on the right. Grey arrows go from s to each u and from each v to t. Arrows from u to v show the nine "
       "edges u1v1, u1v2, u2v1, u3v2, u3v3, u3v4, u4v1, u5v4, u5v5. The four edges " +
       ", ".join(f"u{u}v{v}" for u, v in MATCH) + " of the matching and the arcs to and from them are in the "
       "accent. The nodes u2 and u4 both have the one neighbour v1.")


def short(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx * r / n, p[1] + dy * r / n), (q[0] - dx * r / n, q[1] - dy * r / n)


@figure("d12-flw-matching", size=(FULL * 0.8, 2.4), alt=ALT)
def matching(c):
    mu, mv = {u for u, _ in MATCH}, {v for _, v in MATCH}
    for u, p in L.items():
        a, b = short(S, p, R + 0.03)
        c.arrow(a, b, color="accent" if u in mu else "muted", width=style.CTRL)
    for v, p in RR.items():
        a, b = short(p, T, R + 0.03)
        c.arrow(a, b, color="accent" if v in mv else "muted", width=style.CTRL)
    for u, v in EDGES:
        on = (u, v) in MATCH
        a, b = short(L[u], RR[v], R + 0.03)
        c.arrow(a, b, color="accent" if on else "ink", width=style.CURVE if on else style.CTRL)
    for name, p in [("s", S), ("t", T)] + [(f"u_{u}", p) for u, p in L.items()] + [(f"v_{v}", p) for v, p in RR.items()]:
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, name, pos="center", size="scriptsize")
