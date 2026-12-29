"""F11, Chapter 6, fig:hits-join. The join Fin(2) * Fin(3) as a graph with five vertices and six edges.

The points inl(0) and inl(1) are in a column on the left and inr(0), inr(1), inr(2) in a column on the right. The
edge glue(i, j) joins inl(i) to inr(j). The square inl(0), inr(0), inl(1), inr(1) is drawn in the accent, and the
other two edges in grey. The program builds the edges from the product Fin(2) x Fin(3), checks that there are six,
that the square is a cycle of four of them, that no edge passes through a vertex other than its ends, and that the
connected graph has 6 - 5 + 1 = 2 independent cycles, as the text says.
"""

import numpy as np

from mhb.figlib import figure

W, H = 3.0, 2.2
XL, XR = 0.85, 2.15
L = {i: np.array([XL, 1.45 - 0.7 * i]) for i in range(2)}
R = {j: np.array([XR, 1.8 - 0.7 * j]) for j in range(3)}
EDGES = [(i, j) for i in range(2) for j in range(3)]
assert len(EDGES) == 6
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
# The square as a closed walk inl(0) - inr(0) - inl(1) - inr(1) - inl(0): each step is an edge of the join.
WALK = [("l", 0), ("r", 0), ("l", 1), ("r", 1), ("l", 0)]
for a, b in zip(WALK, WALK[1:]):
    i, j = (a[1], b[1]) if a[0] == "l" else (b[1], a[1])
    assert (i, j) in EDGES and (i, j) in SQUARE


def seg_dist(p, a, b):
    t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return np.linalg.norm(p - (a + t * (b - a)))


VERTS = list(L.values()) + list(R.values())
for i, j in EDGES:
    for v in VERTS:
        if not (np.allclose(v, L[i]) or np.allclose(v, R[j])):
            assert seg_dist(v, L[i], R[j]) > 0.2
# The graph is connected (every inl(i) meets inr(0)), so it has E - V + 1 = 2 independent cycles.
V, E = len(VERTS), len(EDGES)
assert all((i, 0) in EDGES for i in range(2)) and all((0, j) in EDGES for j in range(3))
assert E - V + 1 == 2
ALT = ("Two points on the left named inl of 0 and inl of 1, and three points on the right named inr of 0, inr of 1 "
       "and inr of 2. Each left point is joined to each right point by an edge, six edges in all. The four edges "
       "of the square through inl of 0, inr of 0, inl of 1 and inr of 1 are colored.")


@figure("f11-hits-join", size=(W, H), alt=ALT)
def join(c):
    c.view(0, W, 0, H)
    for i, j in EDGES:
        if (i, j) in SQUARE:
            c.curve([L[i], R[j]], width=1.0)
        else:
            c.path([L[i], R[j]], color="muted", width=0.6)
    for i in range(2):
        c.point(L[i], r"\mathrm{inl}(%d)" % i, pos="left", size="footnotesize")
    for j in range(3):
        c.point(R[j], r"\mathrm{inr}(%d)" % j, pos="right", size="footnotesize")
