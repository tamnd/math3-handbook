"""D13, Chapter 1, fig:dlw-points. The sequence 5, 2, 8, 6, 3, 9, 1, 7, 4 as the points (i, a_i). Checked: the
longest increasing subsequence has three terms and the longest decreasing one four, 2, 3, 4 and 8, 6, 3, 1 are such
subsequences, and they share only the term 3."""

from itertools import combinations

from mhb.figlib import figure

A = [5, 2, 8, 6, 3, 9, 1, 7, 4]
IDX = range(1, len(A) + 1)


def longest(sign):
    best = {}
    for j in IDX:
        best[j] = 1 + max((best[i] for i in range(1, j) if sign * (A[j - 1] - A[i - 1]) > 0), default=0)
    return max(best.values())


assert longest(1) == 3 and longest(-1) == 4
UP = [i for i in IDX if A[i - 1] in (2, 3, 4)]
DOWN = [i for i in IDX if A[i - 1] in (8, 6, 3, 1)]
assert [A[i - 1] for i in UP] == [2, 3, 4] and [A[i - 1] for i in DOWN] == [8, 6, 3, 1]
assert set(UP) & set(DOWN) == {5} and A[4] == 3
assert all(A[i - 1] < A[j - 1] for i, j in combinations(UP, 2))
assert all(A[i - 1] > A[j - 1] for i, j in combinations(DOWN, 2))

ALT = ("Axes with i from 1 to 9 to the right and a_i from 1 to 9 up. Nine dots at the points (1, 5), (2, 2), (3, 8), "
       "(4, 6), (5, 3), (6, 9), (7, 1), (8, 7) and (9, 4). A rising line in one color joins (2, 2), (5, 3) and "
       "(9, 4). A falling line in a second color joins (3, 8), (4, 6), (5, 3) and (7, 1). The two lines cross at "
       "(5, 3).")


@figure("d13-dlw-points", size=(3.7, 2.9), aspect="equal", alt=ALT)
def points(c):
    c.axes(0, 9.4, 0, 9.4, xlabel="i", ylabel="a_i", xticks=list(IDX), yticks=list(IDX), grid=True)
    c.polyline([(i, A[i - 1]) for i in UP], color="series1", width=1.4)
    c.polyline([(i, A[i - 1]) for i in DOWN], color="series2", width=1.4, dash="dashed")
    for i in IDX:
        col = "series1" if i in UP and i not in DOWN else ("series2" if i in DOWN and i not in UP else "ink")
        c.point((i, A[i - 1]), color=col, r=2.4)
