"""A3, Chapter 11, fig:pres-rank-formula. The rank n(k - 1) + 1 of a subgroup of index n in F_k.

For k = 2, 3, 4 the program plots the rank against the index n = 1, ..., 6, and checks two cases by counting edges of
a Schreier graph: n vertices with nk edges, of which n - 1 lie in a spanning tree.
"""

from mhb.figlib import figure


def rank(n, k):
    return n * (k - 1) + 1


for n in range(1, 7):
    for k in (2, 3, 4):
        assert n * k - (n - 1) == rank(n, k)
assert rank(2, 2) == 3 and rank(3, 2) == 4 and rank(1, 3) == 3

ALT = ("Points of rank against index n from 1 to 6 for three free groups. For F_2 the ranks are 2, 3, 4, 5, 6, 7, for "
       "F_3 they are 3, 5, 7, 9, 11, 13, and for F_4 they are 4, 7, 10, 13, 16, 19. Each family lies on a line "
       "through the point n = 0, rank 1.")


@figure("a3-pres-rank-formula", size=(3.4, 2.6), alt=ALT)
def plot(c):
    sy = 0.15
    c.axes(0, 6.3, 0, 20 * sy, xlabel="n", ylabel=r"\text{rank}", xticks=range(1, 7),
           yticks=[k * 5 * sy for k in range(1, 5)], yticklabels=["5", "10", "15", "20"])
    for k, col in ((2, "series1"), (3, "series2"), (4, "series3")):
        c.path([(0, sy), (6, rank(6, k) * sy)], color=col, width=0.6, dash="dashed")
        for n in range(1, 7):
            c.point((n, rank(n, k) * sy), color=col, r=1.8)
        c.label((6, rank(6, k) * sy), "F_%d" % k, pos="right", size="footnotesize", color=col, gap=4)
