"""S18, Chapter 1, fig:dbl-race (04-dbl-linear.md).

Plan A, 100n, and plan B, 2^(n-1), for months n = 1..12. One unit of height stands for 250 coins.
"""
from mhb.figlib import FULL, figure

U = 250
A = {n: 100 * n for n in range(1, 13)}
B = {n: 2 ** (n - 1) for n in range(1, 13)}
assert all(A[n] > B[n] for n in range(1, 12)) and B[12] > A[12]


@figure("s18-dbl-race", size=(FULL * 0.85, 2.6), alt="Two sets of points for the months 1 to 12. Plan A lies on a straight line that rises to 1200. Plan B stays near zero for many months, then bends up sharply and passes plan A between months 11 and 12, reaching 2048.")
def race(c):
    c.axes(0, 12.7, 0, 8.6, xlabel=r"\text{month}", ylabel=r"\text{coins}", xticks=[2, 4, 6, 8, 10, 12], yticks=[2, 4, 6, 8],
           yticklabels=["500", "1000", "1500", "2000"])
    c.function(lambda x: 100 * x / U, 0, 12.4, color="series2")
    c.points([(n, A[n] / U) for n in A], color="series2")
    c.path([(n, B[n] / U) for n in B], color="series1")
    c.points([(n, B[n] / U) for n in B], color="series1")
    c.label((12.4, 100 * 12.4 / U), r"\text{A}", pos="right", color="series2")
    c.label((12, B[12] / U), r"\text{B}", pos="right", color="series1")
