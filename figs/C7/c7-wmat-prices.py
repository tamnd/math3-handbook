"""C7, Chapter 5, fig:wmat-prices. The table of costs with a price at each row and each column.

The program checks that no two prices give more than the number in their place, finds the tight places, and checks by a
complete search that 6 is the least cost and that only one assignment uses tight places."""

from itertools import permutations

from mhb.figlib import WIDE, figure, tint

COST = [[3, 1, 4, 2], [3, 3, 1, 4], [7, 2, 3, 1], [7, 1, 5, 3]]
U, V = [3, 1, 2, 3], [0, -2, 0, -1]
R = range(4)
assert all(U[i] + V[j] <= COST[i][j] for i in R for j in R)
TIGHT = {(i, j) for i in R for j in R if U[i] + V[j] == COST[i][j]}
assert {f"{i + 1}{'abcd'[j]}" for i, j in TIGHT} == {"1a", "1b", "1d", "2c", "3d", "4b"}
BEST = [p for p in permutations(R) if all((i, p[i]) in TIGHT for i in R)]
assert BEST == [(0, 2, 3, 1)] and sum(U) + sum(V) == 6 == min(sum(COST[i][p[i]] for i in R) for p in permutations(R))

ALT = ("A table with the rows 1 to 4 and the columns a to d. Row 1 has 3, 1, 4, 2, row 2 has 3, 3, 1, 4, row 3 has 7, 2, 3, 1 and "
       "row 4 has 7, 1, 5, 3. The prices of the rows are 3, 1, 2, 3, and the prices of the columns are 0, minus 2, 0, minus 1. "
       "The places 1a, 1b, 1d, 2c, 3d and 4b have a thick frame, and 1a, 2c, 3d and 4b are filled.")


@figure("c7-wmat-prices", size=(WIDE, 2.5), alt=ALT)
def prices(c):
    w, h = 1.25, 0.8

    def box(i, j, **kw):
        x, y = w * j, -h * i
        c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], **kw)

    def mid(i, j):
        return (w * (j + 0.5), -h * (i + 0.5))

    for i in R:
        for j in R:
            box(i, j, fill=tint("accent", 0.75) if BEST[0][i] == j else None, color="muted", width=0.5)
    for i, j in sorted(TIGHT):
        x, y, s = w * j, -h * i, 0.06
        c.polygon([(x + s, y - s), (x + w - s, y - s), (x + w - s, y - h + s), (x + s, y - h + s)], color="accent", width=1.4)
    for i in R:
        for j in R:
            c.label(mid(i, j), str(COST[i][j]), pos="center")
        c.label((-1.25, mid(i, 0)[1]), str(i + 1), pos="center")
        c.label((-0.55, mid(i, 0)[1]), f"{U[i]}", pos="center", color="accent")
        c.label((mid(0, i)[0], 0.95), "abcd"[i], pos="center")
        c.label((mid(0, i)[0], 0.35), f"{V[i]}", pos="center", color="accent")
    c.label((-0.55, 0.95), "u_i", pos="center", size="footnotesize", color="accent")
    c.label((-0.55, 0.35), "v_j", pos="center", size="footnotesize", color="accent")
