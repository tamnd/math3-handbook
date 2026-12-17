"""D12, Chapter 9, fig:flw-distances. The distances in the residual network during the Edmonds-Karp algorithm.

The network has eight nodes, the source 0, the sink 7, and fifteen arcs with capacities from 1 to 9. The program runs
the Edmonds-Karp algorithm, with breadth-first search that scans the nodes in increasing order. Before each
augmentation and after the last one it computes the distance from s to each node in the residual network. It checks
that there are five augmentations, that the distance of t is 1, 2, 2, 3, 6 before them and that t is then out of
reach, and that no distance ever decreases (lem:flw-distances). The plot shows the distance of each node against the
number of augmentations done; a node that s cannot reach is drawn on the line marked infinity.
"""

from collections import deque

from mhb.figlib import FULL, figure, style

N = 8
ARCS = [(0, 1, 1), (0, 5, 2), (0, 6, 1), (0, 7, 4), (1, 4, 1), (1, 7, 7), (3, 5, 9), (3, 6, 7), (4, 3, 5),
        (4, 5, 5), (5, 4, 4), (5, 7, 1), (6, 1, 9), (6, 2, 6), (6, 3, 6)]
CAP = {(u, v): c for u, v, c in ARCS}
F = {}


def res(u, v):
    return CAP.get((u, v), 0) - F.get((u, v), 0) + F.get((v, u), 0)


def search():
    par, d, q = {0: None}, {0: 0}, deque([0])
    while q:
        u = q.popleft()
        for v in range(N):
            if v not in d and res(u, v) > 0:
                par[v], d[v] = u, d[u] + 1
                q.append(v)
    return par, [d.get(v) for v in range(N)]


HIST, PATHS = [], []
while True:
    par, dist = search()
    HIST.append(dist)
    if N - 1 not in par:
        break
    p = [N - 1]
    while par[p[-1]] is not None:
        p.append(par[p[-1]])
    p.reverse()
    d = min(res(u, v) for u, v in zip(p, p[1:]))
    for u, v in zip(p, p[1:]):
        b = min(d, F.get((v, u), 0))
        F[(v, u)] = F.get((v, u), 0) - b
        F[(u, v)] = F.get((u, v), 0) + d - b
    PATHS.append(p)

INF = 8
assert len(PATHS) == 5
assert [h[N - 1] for h in HIST] == [1, 2, 2, 3, 6, None]
for a, b in zip(HIST, HIST[1:]):
    assert all((y if y is not None else INF) >= (x if x is not None else INF) for x, y in zip(a, b))
VALUE = sum(F.get((0, v), 0) for v in range(N))
assert VALUE == 8

ALT = ("A plot of the distance from s in the residual network against the number of augmentations, from 0 to 5. "
       "The distance of t, in the accent, is 1, 2, 2, 3, 6 and then infinity. The grey lines of the other six nodes "
       "also never go down; each ends on the top line, marked infinity, or stays level.")


@figure("d12-flw-distances", size=(FULL, 2.1), alt=ALT, aspect="auto")
def distances(c):
    c.axes(-0.3, 5.6, 0, 8.8, xlabel=r"\text{augmentations}", ylabel=r"\text{distance}", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[1, 2, 3, 4, 5, 6], grid=True)
    c.segment((-0.3, INF), (5.6, INF), color="muted", width=style.CTRL, dash="dotted")
    c.label((-0.3, INF), r"\infty", pos="left", size="footnotesize")
    for v in range(1, N):
        ys = [h[v] if h[v] is not None else INF for h in HIST]
        pts = [(k + (v - 1) * 0.03, y) for k, y in enumerate(ys)]
        col = "accent" if v == N - 1 else "muted"
        c.path(pts, color=col, width=style.CURVE if v == N - 1 else style.CTRL)
        for p in pts:
            c.point(p, color=col, r=2.2 if v == N - 1 else 1.5)
    c.label((4.05, 6.3), "t", pos="left", size="footnotesize", color="accent")
