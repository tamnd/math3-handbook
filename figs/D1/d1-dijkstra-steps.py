"""D1, Chapter 16, fig:dijkstra-steps. Dijkstra's algorithm from s on a graph with six vertices, in four frames.

The vertices are s, a, b, c, d, t, with the nine weighted edges sa 4, sb 1, ab 2, ac 5, bc 8, bd 10, cd 2, ct 6 and
dt 3. The frames show the state after s, after b, after a and c, and at the end. Finished vertices are filled; next to
each vertex is its tentative distance D; the edge from P(v) to v is thick. A distance that has just gone down is in the
accent colour. The method: the program runs the algorithm of the text, records the state after each vertex is
finished, and checks the order s, b, a, c, d, t, the final distances 0, 1, 3, 8, 10, 13 and the four drops of the text.
"""

import math

from mhb.figlib import FULL, figure, style, tint

POS = {"s": (0.0, 0.5), "a": (1.0, 1.1), "b": (1.0, -0.1), "c": (2.0, 1.1), "d": (2.0, -0.1), "t": (3.0, 0.5)}
W = {("s", "a"): 4, ("s", "b"): 1, ("a", "b"): 2, ("a", "c"): 5, ("b", "c"): 8, ("b", "d"): 10, ("c", "d"): 2,
     ("c", "t"): 6, ("d", "t"): 3}
DPOS = {"s": "left", "a": "above", "b": "below", "c": "above", "d": "below", "t": "right"}
INF = math.inf


def nbrs(u):
    for (x, y), w in W.items():
        if x == u:
            yield y, w
        elif y == u:
            yield x, w


def dijkstra():
    """The states (finished, D, P, drops) after each vertex is finished; drops are the vertices whose D went down."""
    D = {v: INF for v in POS}
    P = {}
    D["s"] = 0
    done, states, order = set(), [], []
    while len(done) < len(POS):
        u = min((v for v in POS if v not in done), key=lambda v: D[v])
        done.add(u)
        order.append(u)
        drops = set()
        for v, w in nbrs(u):
            if v not in done and D[u] + w < D[v]:
                if D[v] < INF:
                    drops.add((v, D[v], D[u] + w))
                D[v], P[v] = D[u] + w, u
        states.append((set(done), dict(D), dict(P), drops))
    return order, states


ORDER, STATES = dijkstra()
assert ORDER == ["s", "b", "a", "c", "d", "t"]
assert [STATES[-1][1][v] for v in ORDER] == [0, 1, 3, 8, 10, 13]
assert [d for st in STATES for d in sorted(st[3])] == [("a", 4, 3), ("c", 9, 8), ("d", 11, 10), ("t", 14, 13)]

# The four frames: after s, after b, after a and c, at the end, each with the state of the frame before; the drops
# shown are those since the frame before.
FRAMES = [(0, -1), (1, 0), (3, 1), (5, 3)]
CAPS = ["after $s$", "after $b$", "after $a$ and $c$", "at the end"]
assert STATES[1][1]["a"] == 3 and STATES[3][1]["t"] == 14 and STATES[5][1]["t"] == 13

ALT = ("Four copies of a graph with six vertices: s on the left, a and c on top, b and d below, t on the right, and "
       "nine edges with weights. In each copy the finished vertices are filled and each vertex has its distance. "
       "First s is finished, with a at 4 and b at 1. Then b, and a drops to 3. Then a and c, with c at 8, d at 10 "
       "and t at 14. At the end all are finished, t has 13, and thick edges s b, b a, a c, c d, d t form a tree.")

R = 0.15


@figure("d1-dijkstra-steps", size=(FULL * 0.95, 3.1), panels=4, cols=2, alt=ALT)
def dijkstra_steps(*cvs):
    for cv, (k, before), cap in zip(cvs, FRAMES, CAPS):
        done, D, P, _ = STATES[k]
        dropped = {v for st in STATES[before + 1:k + 1] for v, _, _ in st[3]}
        tree = {tuple(sorted((P[v], v))) for v in P}
        for (u, v), w in W.items():
            p, q = POS[u], POS[v]
            if (u, v) in tree or (v, u) in tree:
                cv.segment(p, q, color="accent", width=style.CURVE + 0.4)
            else:
                cv.segment(p, q, color="muted", width=style.CTRL)
            cv.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(w), pos="center", size="footnotesize", halo=True,
                     color="muted")
        for v, p in POS.items():
            cv.circle(p, R, color="ink", width=style.CTRL, fill=tint("accent", 0.6) if v in done else "white")
            cv.label(p, v, pos="center", size="footnotesize")
            d = r"\infty" if D[v] == INF else str(D[v])
            cv.label(p, d, pos=DPOS[v], size="footnotesize", gap=5, color="accent" if v in dropped else "ink")
        cv.caption = cap
