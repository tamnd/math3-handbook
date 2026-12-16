"""P2, Chapter 8, fig:perm-u-grid (04-perm-rank-sum.md). The grid of pairs (x_i, y_j) for the bus waits.

Rows are Lan's 12 values and columns Minh's 15 values, both sorted increasingly. A cell is shaded when x_i < y_j.
The shaded cells form a staircase, and their number is U. The program checks U = 132 of the 180 cells, and
W = U + n(n+1)/2 = 252.
"""

from mhb.figlib import FULL, figure, style

X = sorted([0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09])
Y = sorted([1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75])
M, N = len(X), len(Y)
U = sum(x < y for x in X for y in Y)
assert U == 132 and U + N * (N + 1) // 2 == 252

ALT = ("A grid of 12 rows and 15 columns. Rows are Lan's sorted waits, from the shortest at the bottom; columns are "
       "Minh's sorted waits, from the shortest at the left. Shaded cells, where Lan's wait is shorter, fill the "
       "lower right part of the grid below a staircase, 132 of the 180 cells. The upper left part stays white, and "
       "only the first column is white along the bottom rows.")


@figure("p2-perm-u-grid", size=(FULL, 2.6), alt=ALT)
def grid(a):
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            if x < y:
                a.region([(j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)], color="accent", k=0.55, edge=None)
    for i in range(M + 1):
        a.segment((0, i), (N, i), color="muted", width=style.GRID)
    for j in range(N + 1):
        a.segment((j, 0), (j, M), color="muted", width=style.GRID)
    a.label((N / 2, 0), r"y_{(1)}, \dots, y_{(15)} \text{ (Minh)}", pos="below", size="footnotesize", gap=4)
    a.label((0, M / 2), r"x_{(1)}, \dots, x_{(12)} \text{ (Lan)}", pos="left", size="footnotesize", gap=4)
