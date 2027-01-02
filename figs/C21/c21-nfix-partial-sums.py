"""C21, Chapter 3, fig:nfix-partial-sums. The grid V_3 and its image under the partial sums.

For n = 2 and k = 3 the grid V_3 has the 10 points v = (v_0, v_1, v_2) with v_i >= 0 and v_0 + v_1 + v_2 = 3. The
left panel draws v at P(v) = (v_1 + v_2 / 2, v_2 sqrt(3) / 2), the usual picture of the triangle. The right panel
draws the partial sums y = (y_1, y_2) = (v_0, v_0 + v_1). The program checks that the partial sums map V_3 one to one
onto the integer points of Y_3 = {0 <= y_1 <= y_2 <= 3}, and that the sides v_0 = 0, v_1 = 0 and v_2 = 0 go to the
sides y_1 = 0, y_1 = y_2 and y_2 = 3.
"""

import math

from mhb.figlib import figure

K = 3
V = [(a, b, K - a - b) for a in range(K + 1) for b in range(K + 1 - a)]
Y = {v: (v[0], v[0] + v[1]) for v in V}
YK = {(a, b) for a in range(K + 1) for b in range(a, K + 1)}
assert len(V) == 10 and set(Y.values()) == YK and len(set(Y.values())) == len(V)
SIDE_Y = [lambda y: y[0] == 0, lambda y: y[0] == y[1], lambda y: y[1] == K]
for j in range(3):
    assert all((v[j] == 0) == SIDE_Y[j](Y[v]) for v in V)

S3 = math.sqrt(3) / 2
DX = 4.8  # the shift of the right panel


def P(v):
    return (v[1] + v[2] / 2, v[2] * S3)


def Q(y):
    return (DX + y[0] * S3, y[1] * S3)


# the corners (3,0,0), (0,3,0), (0,0,3) and the sides v_j = 0 (the side opposite the corner e_j)
CORNERS = [(K, 0, 0), (0, K, 0), (0, 0, K)]
COLORS = ["series1", "series2", "series3"]

ALT = ("Left: a triangle with 10 grid points, the grid V_3, with its three sides v_0 = 0, v_1 = 0 and v_2 = 0 in "
       "three colors. Right: the same 10 points after the partial sums y_1 = v_0 and y_2 = v_0 + v_1, in a "
       "triangle with a vertical side y_1 = 0, a diagonal side y_1 = y_2 and a top side y_2 = 3, in the same three "
       "colors.")


@figure("c21-nfix-partial-sums", size=(4.9, 2.2), alt=ALT)
def partial_sums(p):
    p.view(-0.8, DX + 3.6, -0.6, 3.3)
    for j in range(3):
        a, b = [c for i, c in enumerate(CORNERS) if i != j]
        p.segment(P(a), P(b), color=COLORS[j], width=1.3)
        p.segment(Q(Y[a]), Q(Y[b]), color=COLORS[j], width=1.3)
    for v in V:
        p.point(P(v), r=1.7)
        p.point(Q(Y[v]), r=1.7)
    p.label(((P(CORNERS[1])[0] + P(CORNERS[2])[0]) / 2, (P(CORNERS[1])[1] + P(CORNERS[2])[1]) / 2), "v_0 = 0",
            pos="above right", color="series1", gap=4)
    p.label(((P(CORNERS[0])[0] + P(CORNERS[2])[0]) / 2, (P(CORNERS[0])[1] + P(CORNERS[2])[1]) / 2), "v_1 = 0",
            pos="above left", color="series2", gap=4)
    p.label((1.5, 0), "v_2 = 0", pos="below", color="series3", gap=5)
    p.label(Q((0, 1.5)), "y_1 = 0", pos="left", color="series1", gap=5)
    p.label(Q((1.5, 1.5)), "y_1 = y_2", pos="below right", color="series2", gap=4)
    p.label(Q((1.5, 3)), "y_2 = 3", pos="above", color="series3", gap=5)
    for v, pos in zip(CORNERS, ("below left", "below right", "above")):
        p.label(P(v), "(%d, %d, %d)" % v, pos=pos, size="footnotesize", gap=4)
    p.arrow((3.3, 1.3), (DX - 0.9, 1.3), color="muted", width=0.7)
