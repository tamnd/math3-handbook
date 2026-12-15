"""T1, Chapter 6, fig:sqs-four-squares. The least number of positive squares with sum n, for n <= 100.

Among n <= 100, 10 are squares, 33 need two squares, 42 need three and 15 need four. The 15 that need four are
exactly the numbers 4^a (8b + 7) up to 100: 7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95. The program
computes the least numbers by dynamic programming and checks the counts and the list.
"""

from mhb.figlib import FULL, figure

N = 100
SQ = [k * k for k in range(1, 11)]
LEAST = [0] * (N + 1)
for n in range(1, N + 1):
    LEAST[n] = min(LEAST[n - s] + 1 for s in SQ if s <= n)


def bad(n):
    while n % 4 == 0:
        n //= 4
    return n % 8 == 7


assert [sum(1 for n in range(1, N + 1) if LEAST[n] == k) for k in (1, 2, 3, 4)] == [10, 33, 42, 15]
assert [n for n in range(1, N + 1) if LEAST[n] == 4] == [n for n in range(1, N + 1) if bad(n)]

ALT = ("Bars of the least number of positive squares that add up to n, for n from 1 to 100; heights are 1, 2, 3 "
       "or 4. The 15 bars of height 4 are orange: n = 7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92 and 95, "
       "the numbers of the form 4 to the a times (8b + 7). No bar is higher than 4.")


@figure("t1-sqs-four-squares", size=(FULL, 1.6), alt=ALT, aspect="auto")
def bars(c):
    c.axes(0, N + 2, 0, 4.6, xlabel="n", ylabel="\\text{squares}", xticks=[1, 20, 40, 60, 80, 100],
           yticks=[1, 2, 3, 4], over=0.3)
    for n in range(1, N + 1):
        c.segment((n, 0), (n, LEAST[n]), color="series2" if LEAST[n] == 4 else "series1", width=1.6)
