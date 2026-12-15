"""S18, Chapter 5, fig:cmpd-often (02-cmpd-periods.md).

1000(1 + 0.12/n)^n for n = 1..24, and n = 52 and 365 drawn at x = 28 and 31 after a break in the axis.
The height is the amount minus 1120.
"""
from mhb.figlib import FULL, figure


def A(n):
    return 1000 * (1 + 0.12 / n) ** n


assert round(A(1), 2) == 1120 and round(A(24), 2) == 1127.16 and round(A(52), 2) == 1127.34 and round(A(365), 2) == 1127.47
assert all(A(n) < A(n + 1) for n in range(1, 400)) and A(10 ** 6) < 1127.50


@figure("s18-cmpd-often", size=(FULL * 0.85, 2.6), alt="Points for n from 1 to 24 rise from 1120 to about 1127.16, fast at first and then more and more slowly. After a break in the axis, points for n = 52 and n = 365 lie at 1127.34 and 1127.47, under a dashed line at 1127.50.")
def often(c):
    c.axes(0, 32, 0, 8, xlabel="n", ylabel="", xticks=[1, 6, 12, 18, 24, 28, 31],
           xticklabels=["1", "6", "12", "18", "24", "52", "365"], yticks=[0, 2, 4, 6],
           yticklabels=["1120", "1122", "1124", "1126"], zero="")
    c.points([(n, A(n) - 1120) for n in range(1, 25)], color="series1")
    c.points([(28, A(52) - 1120), (31, A(365) - 1120)], color="series1")
    for x in (25.8, 26.2):
        c.segment((x - 0.2, -0.3), (x + 0.2, 0.3), color="ink")
    c.segment((0, 7.5), (32, 7.5), color="series2", dash="dashed")
    c.label((32, 7.5), "1127.50", pos="right", size="footnotesize", color="series2")
