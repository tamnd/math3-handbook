"""S24, Chapter 10, fig:are-errors (03-are-midpoint-trapezoid.md).

The errors of three sums for the area ln 2 under y = 1/x from 1 to 2, for n = 1, ..., 12 strips: the left sum (its
error is about 1/(4n)), the trapezoid sum (about 1/(16 n^2)) and the midpoint sum (about 1/(32 n^2), with the other
sign; the figure shows the size).
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: 1 / x
A = math.log(2)


def sums(n):
    w = 1 / n
    left = sum(f(1 + k * w) for k in range(n)) * w
    right = sum(f(1 + (k + 1) * w) for k in range(n)) * w
    mid = sum(f(1 + (k + 0.5) * w) for k in range(n)) * w
    return left - A, (left + right) / 2 - A, A - mid


E = {n: sums(n) for n in range(1, 13)}
assert abs(E[10][0] - 0.025) < 1e-3 and abs(E[10][1] - 0.000625) < 1e-5 and abs(E[10][2] - 0.0003125) < 1e-5
assert all(e[0] > e[1] > e[2] > 0 for e in E.values())

COL = ["series1", "series2", "series3"]
ALT = ("Axes with the number of strips n from 1 to 12 and the error from 0 to 0.3. Three rows of dots. The errors of "
       "the left sum start at 0.31 and fall slowly, to 0.025 at n = 10. The errors of the trapezoid sum start at "
       "0.057 and the errors of the midpoint sum at 0.026; both drop almost to 0 by n = 3 and stay there.")


@figure("s24-are-errors", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def errors(c):
    c.axes(0, 12.8, 0, 0.33, xlabel="n", ylabel="", xticks=[1, 4, 8, 12], yticks=[0.1, 0.2, 0.3], over=0.02)
    for n, e in E.items():
        c.point((n, e[0]), color=COL[0], r=1.7)
        c.point((n, e[1]), color=COL[1], r=1.7, hollow=True)
        c.point((n, e[2]), color=COL[2], r=1.2)
    for k, (name, hollow, r) in enumerate([("left sum", False, 1.7), ("trapezoid sum", True, 1.7),
                                           ("midpoint sum", False, 1.2)]):
        y = 0.29 - 0.045 * k
        c.point((7.6, y), color=COL[k], r=r, hollow=hollow)
        c.label((7.8, y), name, pos="right", size="footnotesize", math=False)
