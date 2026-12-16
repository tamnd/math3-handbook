"""D12, Chapter 6, fig:gra-dfs-intervals. The discovery and finish times of a depth-first search as nested intervals.

The running example of sec:gra-dfs has the vertices a to h and the arcs ab, ac, bc, bd, ca, de, ef, fd, gh, hg, he, with
the lists in alphabetical order. Each vertex gets a bar from d(v) to f(v) on a time axis from 1 to 16, one row per
vertex in the order of discovery. The program runs the search, checks the
times stated in the text, the parents, and the parenthesis lemma: two intervals nest or do not meet.
"""

from mhb.figlib import FULL, figure, style, tint

V = "abcdefgh"
ARCS = ["ab", "ac", "bc", "bd", "ca", "de", "ef", "fd", "gh", "hg", "he"]
OUT = {v: sorted(a[1] for a in ARCS if a[0] == v) for v in V}


def dfs():
    d, f, parent, t = {}, {}, {}, 0

    def visit(u):
        nonlocal t
        t += 1
        d[u] = t
        for v in OUT[u]:
            if v not in d:
                parent[v] = u
                visit(v)
        t += 1
        f[u] = t

    for u in V:
        if u not in d:
            parent[u] = None
            visit(u)
    return d, f, parent


D, F, PARENT = dfs()
assert [(D[v], F[v]) for v in V] == [(1, 12), (2, 11), (3, 4), (5, 10), (6, 9), (7, 8), (13, 16), (14, 15)]
for u in V:
    for v in V:
        if u < v:
            nest = D[u] < D[v] < F[v] < F[u] or D[v] < D[u] < F[u] < F[v]
            apart = F[u] < D[v] or F[v] < D[u]
            assert nest or apart
assert PARENT == {"a": None, "b": "a", "c": "b", "d": "b", "e": "d", "f": "e", "g": None, "h": "g"}


ROWS = sorted(V, key=lambda v: D[v])

ALT = ("A time axis from 1 to 16 with eight horizontal bars, one for each vertex a to h in the order of discovery. The "
       "bar of a runs from 1 to 12, b from 2 to 11, c from 3 to 4, d from 5 to 10, e from 6 to 9, f from 7 to 8, g from "
       "13 to 16 and h from 14 to 15. Each bar lies inside the bar of its parent in the search forest.")

DY, H = 0.42, 0.13


@figure("d12-gra-dfs-intervals", size=(FULL * 0.9, 2.3), alt=ALT)
def intervals(c):
    n = len(ROWS)
    y0 = -n * DY - 0.15
    c.segment((0.5, y0), (16.5, y0), color="ink", width=style.AXIS)
    for t in range(1, 17):
        c.segment((t, y0), (t, y0 - 0.08), color="ink", width=style.AXIS)
        c.label((t, y0 - 0.08), str(t), pos="below", size="scriptsize", gap=1.5)
        c.segment((t, y0), (t, -0.1), color="muted", width=style.CONSTR, dash="dotted")
    for i, v in enumerate(ROWS):
        y = -(i + 0.5) * DY
        c.rounded_rect(D[v], y - H, F[v], y + H, 0.06, color="ink", width=style.CTRL,
                       fill=tint("accent", 0.85))
        c.label((D[v], y), v, pos="left", size="footnotesize", gap=4)
