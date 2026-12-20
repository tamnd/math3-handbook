"""D2, Chapter 5, fig:ptid-durfee. A Ferrers diagram cut into its Durfee square and two smaller diagrams.

The partition is 8 + 7 + 6 + 5 + 3 + 2 + 2 + 1 of 34. The method: the program finds the largest k with lambda_k >= k,
which is 4, and checks that the cells right of the square form the partition 4 + 3 + 2 + 1 with at most 4 parts, that
the cells below form 3 + 2 + 2 + 1 with parts at most 4, and that 16 + 10 + 8 = 34.
"""

from mhb.figlib import WIDE, figure, style, tint

LAM = [8, 7, 6, 5, 3, 2, 2, 1]
K = max(k for k in range(len(LAM) + 1) if k == 0 or LAM[k - 1] >= k)
RIGHT = [a - K for a in LAM[:K] if a > K]
BELOW = LAM[K:]
assert K == 4 and RIGHT == [4, 3, 2, 1] and BELOW == [3, 2, 2, 1]
assert K * K + sum(RIGHT) + sum(BELOW) == sum(LAM) == 34

ALT = ("A Ferrers diagram of 34 squares with rows of 8, 7, 6, 5, 3, 2, 2 and 1 squares. The top left 4 by 4 square "
       "is coloured as the Durfee square. The squares to its right form rows of 4, 3, 2 and 1, and the squares below "
       "it form rows of 3, 2, 2 and 1, each in its own colour.")


def colour(i, j):
    if i < K and j < K:
        return tint("series1", 0.35)
    return tint("series2", 0.55) if i < K else tint("series3", 0.55)


@figure("d2-ptid-durfee", size=(WIDE, 2.3), alt=ALT)
def durfee(c):
    for i, a in enumerate(LAM):
        for j in range(a):
            c.polygon([(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)], fill=colour(i, j), color="ink",
                      width=style.CTRL)
    c.polygon([(0, 0), (K, 0), (K, -K), (0, -K)], color="ink", width=style.CURVE)
    c.label((K / 2, -K / 2), r"4 \times 4", pos="center", size="footnotesize", halo=True)
    c.label((8.3, -1.5), r"\text{at most 4 rows}", pos="right", size="footnotesize", color="series2")
    c.label((3.3, -6.5), r"\text{parts at most 4}", pos="right", size="footnotesize", color="series3")
