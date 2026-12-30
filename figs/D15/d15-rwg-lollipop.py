"""D15, Chapter 5, fig:rwg-lollipop. The lollipop graph L(6, 3) and the mean time from the clique to the end.

The program solves the first-step equations for the mean times H(x, 8) with fractions, and checks H(0, 8) = 104,
the crossing times H(5, 8) - H(6, 8) = 31, H(6, 8) - H(7, 8) = 33, H(7, 8) = 35, and H(0, 8) - H(5, 8) = 5.
"""

import math
from fractions import Fraction
from itertools import combinations

from mhb.figlib import figure, style

N = 9
EDGES = list(combinations(range(6), 2)) + [(5, 6), (6, 7), (7, 8)]
assert len(EDGES) == 18


def hitting(target):
    adj = {v: [] for v in range(N)}
    for a, b in EDGES:
        adj[a].append(b)
        adj[b].append(a)
    rows = [v for v in range(N) if v != target]
    m = len(rows)
    A = [[Fraction(0)] * (m + 1) for _ in range(m)]
    for i, v in enumerate(rows):
        A[i][i] += 1
        A[i][m] = Fraction(1)
        for w in adj[v]:
            if w != target:
                A[i][rows.index(w)] -= Fraction(1, len(adj[v]))
    for col in range(m):
        p = next(r for r in range(col, m) if A[r][col] != 0)
        A[col], A[p] = A[p], A[col]
        A[col] = [x / A[col][col] for x in A[col]]
        for r in range(m):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    h = [Fraction(0)] * N
    for i, v in enumerate(rows):
        h[v] = A[i][m]
    return h


H = hitting(8)
assert H[0] == 104
CROSS = [H[5] - H[6], H[6] - H[7], H[7] - H[8]]
assert CROSS == [31, 33, 35]
assert H[0] - H[5] == 5

ALT = ("A clique of six vertices, 0 to 5, drawn as a hexagon with all its diagonals, and a path of three edges from "
       "the vertex 5 at the right of the hexagon to the vertices 6, 7 and 8. The vertex 0, at the left of the "
       "hexagon, is circled as the start of the walker. The three path edges carry the numbers 31, 33 and 35 in "
       "color, and a note below the path says H(0, 8) = 104.")

R = 0.75
CLIQUE = [(R * math.cos(math.pi - k * math.pi / 3), R * math.sin(math.pi - k * math.pi / 3)) for k in range(6)]
CLIQUE = [CLIQUE[0], CLIQUE[1], CLIQUE[2], CLIQUE[5], CLIQUE[4], CLIQUE[3]]
PATH = [(R + 0.95 * k, 0.0) for k in range(1, 4)]
POS = CLIQUE + PATH
NAME_POS = ["left", "above left", "above right", "below left", "below right", "above"] + ["above"] * 3


@figure("d15-rwg-lollipop", size=(0.75 * 5.3, 1.9), aspect="equal", alt=ALT)
def draw(c):
    for a, b in EDGES:
        if b <= 5:
            c.segment(POS[a], POS[b], width=style.CONSTR)
        else:
            c.segment(POS[a], POS[b], width=style.VECTOR)
    for (a, b), t in zip([(5, 6), (6, 7), (7, 8)], CROSS):
        mx = (POS[a][0] + POS[b][0]) / 2
        c.label((mx, 0.0), str(t), pos="below", color="series1", size="footnotesize", gap=4.0)
    for v in range(N):
        c.point(POS[v], r=2.3)
        c.label(POS[v], str(v), pos=NAME_POS[v], size="footnotesize", gap=9.0 if v == 0 else 4.5)
    c.circle(POS[0], 0.13, color="series2", width=style.VECTOR)
    c.label(((POS[5][0] + POS[8][0]) / 2, -0.62), "H(0, 8) = 104", pos="center", size="footnotesize")
