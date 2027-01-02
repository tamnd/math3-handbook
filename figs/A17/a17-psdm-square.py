"""A17, Chapter 7, fig:psdm-square. One matrix D, read as squared distances and as distances.

D = [[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]]. The method: the program takes the corners p1 = (1, 0),
p2 = (1, 1), p3 = (0, 1), p4 = (0, 0) of the unit square and checks that their squared distances form D, and that
the matrix F = [d_i4 + d_j4 - d_ij] has the eigenvalues 6, 2, 0, 0 and equals 2 times the Gram matrix. It then
computes the distances on the cycle 1-2-3-4-1 by breadth first search, checks that they form D too, and checks that
x^T (D o D) x = 8 > 0 for x = (1, -1, 1, -1), whose entries sum to 0.
"""

from collections import deque

import numpy as np

from mhb.figlib import FULL, figure, style

D = np.array([[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]], float)
P = np.array([(1, 0), (1, 1), (0, 1), (0, 0)], float)
SQ = np.array([[np.sum((p - q) ** 2) for q in P] for p in P])
assert np.array_equal(SQ, D)
F = np.array([[D[i, 3] + D[j, 3] - D[i, j] for j in range(4)] for i in range(4)])
assert np.allclose(F, 2 * P @ P.T)
assert np.allclose(np.sort(np.linalg.eigvalsh(F)), [0, 0, 2, 6])

EDGES = [(0, 1), (1, 2), (2, 3), (3, 0)]
ADJ = {i: [] for i in range(4)}
for i, j in EDGES:
    ADJ[i].append(j)
    ADJ[j].append(i)


def bfs(s):
    dist = {s: 0}
    todo = deque([s])
    while todo:
        v = todo.popleft()
        for w in ADJ[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                todo.append(w)
    return [dist[i] for i in range(4)]


assert np.array_equal(np.array([bfs(i) for i in range(4)], float), D)
x = np.array([1, -1, 1, -1], float)
assert x.sum() == 0 and x @ (D * D) @ x == 8

ALT = ("Two panels. Left: the unit square with the corners p1 to p4; the four sides are labeled 1 and the two "
       "dashed diagonals are labeled 2, the squared distances. Right: a cycle of four vertices, drawn as a "
       "diamond, labeled 1 to 4; its four edges are labeled 1, and dotted segments join the opposite vertices with "
       "the label 2, their distance in the graph.")


@figure("a17-psdm-square", size=(FULL, 2.0), panels=2, alt=ALT)
def square(a, b):
    a.view(-0.55, 1.55, -0.35, 1.35)
    for i, j in EDGES:
        a.segment(P[i], P[j], color="accent", width=style.CURVE)
        m = (P[i] + P[j]) / 2
        out = m - (0.5, 0.5)
        a.label(m, r"1", pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    a.segment(P[0], P[2], color="muted", width=style.CTRL, dash="dashed")
    a.segment(P[1], P[3], color="muted", width=style.CTRL, dash="dashed")
    a.label((0.5, 0.5), r"2", pos="right", size="footnotesize", gap=6)
    names = [r"p_1", r"p_2", r"p_3", r"p_4"]
    where = ["below right", "above right", "above left", "below left"]
    for p, nm, w in zip(P, names, where):
        a.point(p, nm, pos=w)
    a.caption = r"squared distances: $D$"
    Q = np.array([(0.5, -0.25), (1.25, 0.5), (0.5, 1.25), (-0.25, 0.5)])
    b.view(-0.55, 1.55, -0.35, 1.35)
    for i, j in EDGES:
        b.segment(Q[i], Q[j], color="accent", width=style.CURVE)
        m = (Q[i] + Q[j]) / 2
        out = m - (0.5, 0.5)
        b.label(m, r"1", pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    b.segment(Q[0], Q[2], color="muted", width=style.CTRL, dash="dotted")
    b.segment(Q[1], Q[3], color="muted", width=style.CTRL, dash="dotted")
    b.label((0.5, 0.5), r"2", pos="above right", size="footnotesize", gap=5)
    where = ["below", "right", "above", "left"]
    for k, (q, w) in enumerate(zip(Q, where)):
        b.point(q, str(k + 1), pos=w)
    b.caption = r"distances on the cycle: $D$"
