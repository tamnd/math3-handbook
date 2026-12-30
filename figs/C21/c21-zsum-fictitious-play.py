"""C21, Chapter 2, fig:zsum-fictitious-play. Fictitious play in matching pennies.

The row player wins 1 when the two coins match and loses 1 otherwise. Both players start with Heads (strategy 0).
At each later step the row player plays a best reply to the empirical mixture of the column player, and the column
player a best reply to that of the row player, with ties broken to Heads. The program runs 300 steps in exact
arithmetic, and checks the gaps f(t) = 2, 1, 4/3, 1 for t = 1, ..., 4 and f(200) = 1/10 with 95 Heads for each player
after 200 steps, as the Go package examples/C21/zerosum finds. The path joins the points (x_1(t), y_1(t)).
"""

from fractions import Fraction as F

from mhb.figlib import figure

A = [[1, -1], [-1, 1]]
STEPS = 300
rows, cols = [0, 0], [0, 0]
row_sum, col_sum = [0, 0], [0, 0]  # t (A y(t))_i and t (x(t)^T A)_j
i = j = 0
path, gaps = [], []
for t in range(1, STEPS + 1):
    rows[i] += 1
    cols[j] += 1
    for a in range(2):
        row_sum[a] += A[a][j]
        col_sum[a] += A[i][a]
    hi = 1 if row_sum[1] > row_sum[0] else 0
    lo = 1 if col_sum[1] < col_sum[0] else 0
    gaps.append(F(row_sum[hi] - col_sum[lo], t))
    path.append((F(rows[0], t), F(cols[0], t)))
    if t == 200:
        assert gaps[-1] == F(1, 10) and rows[0] == 95 and cols[0] == 95
    i, j = hi, lo
assert gaps[:4] == [2, 1, F(4, 3), 1] and path[0] == (1, 1)
assert all(g >= 0 for g in gaps)

ALT = ("A square with x_1, the share of Heads of the row player, across and y_1, the share of Heads of the column "
       "player, up, both from 0 to 1. A thin accent path starts at the corner (1, 1) and turns around the marked "
       "center (1/2, 1/2) clockwise in loops that come slowly closer to the center.")


@figure("c21-zsum-fictitious-play", size=(2.6, 2.6), alt=ALT)
def fictitious(p):
    p.axes(0, 1, 0, 1, xlabel="x_1", ylabel="y_1", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1),
           xticklabels=("0", r"\tfrac12", "1"), yticklabels=("0", r"\tfrac12", "1"), over=0.04)
    p.polyline([(float(a), float(b)) for a, b in path], color="accent", width=0.7)
    p.point((1, 1), r=1.7)
    p.point((0.5, 0.5), r=1.9)
