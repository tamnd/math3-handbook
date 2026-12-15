"""S18, Chapter 6, fig:enum-balance (01-enum-more-often.md).

The base 1 + 1/n with the exponents sqrt(n), n and n^2, for n = 1..30. The row with n^2 leaves the picture at n = 3.
"""
import math

from mhb.figlib import FULL, figure

N = range(1, 31)
root = [(n, (1 + 1 / n) ** math.sqrt(n)) for n in N]
same = [(n, (1 + 1 / n) ** n) for n in N]
sq = [(n, (1 + 1 / n) ** (n * n)) for n in N]
assert all(root[i][1] > root[i + 1][1] for i in range(29)) and root[-1][1] < 1.2
assert all(p[1] < 3 for p in same) and round(1.1 ** 100) == 13781
TOP = 5.6
shown = [p for p in sq if p[1] <= TOP]
assert [p[0] for p in shown] == [1, 2]


@figure("s18-enum-balance", size=(FULL * 0.85, 2.4), aspect="auto", alt="Three rows of points for n = 1 to 30. The row with exponent square root of n falls from 2 towards 1. The row with exponent n rises from 2 and levels off below 3. The row with exponent n squared jumps from 2 to about 5 and then leaves the top of the picture.")
def fig(c):
    c.axes(0, 31, 0, TOP, xlabel=r"n", ylabel="", xticks=[5, 10, 15, 20, 25, 30], yticks=[1, 2, 3, 4, 5])
    c.segment((0, 1), (31, 1), color="light")
    c.points(root, color="series1", r=1.2)
    c.points(same, color="series2", r=1.2)
    c.points(shown, color="series3", r=1.4)
    c.arrow((2.6, 5.0), (3.2, TOP + 0.1), color="series3")
    c.label((31, root[-1][1]), r"\left(1 + \tfrac1n\right)^{\sqrt n}", pos="right", size="scriptsize", color="series1")
    c.label((31, same[-1][1]), r"\left(1 + \tfrac1n\right)^{n}", pos="right", size="scriptsize", color="series2")
    c.label((3.4, TOP), r"\left(1 + \tfrac1n\right)^{n^2}", pos="right", size="scriptsize", color="series3")
