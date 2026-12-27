"""N23, Chapter 12, fig:chba-exchange. Two steps of the exchange method for exp(x), degree 2, start -1, -1/3, 1/3, 1.

The program solves the four linear equations of each step, finds the point of the largest error on a fine grid, and checks the levels 0.0391
and 0.0443 and the largest errors 0.0525 at 0.5585 and 0.0466 at -0.4355.
"""

import math

from mhb.figlib import FULL, figure


def solve(A):
    n = len(A)
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        for r in range(n):
            if r != i:
                t = A[r][i] / A[i][i]
                A[r] = [u - t * v for u, v in zip(A[r], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


def leveled(xs):
    return solve([[1.0, x, x * x, (-1.0) ** i, math.exp(x)] for i, x in enumerate(xs)])


def error(c, x):
    return math.exp(x) - c[0] - x * (c[1] + x * c[2])


def worst(c):
    return max((-1 + k / 20000 for k in range(40001)), key=lambda x: abs(error(c, x)))


FIRST = [-1.0, -1 / 3, 1 / 3, 1.0]
C1 = leveled(FIRST)
X1 = worst(C1)
SECOND = [-1.0, -1 / 3, X1, 1.0]
C2 = leveled(SECOND)
X2 = worst(C2)
assert abs(abs(C1[3]) - 0.0391449) < 1e-7 and abs(X1 - 0.5585) < 1e-4 and abs(abs(error(C1, X1)) - 0.0525) < 5e-5
assert abs(abs(C2[3]) - 0.0443125) < 1e-7 and abs(X2 + 0.4355) < 1e-4 and abs(abs(error(C2, X2)) - 0.0466) < 5e-5

ALT = ("Two error curves over x from minus 1 to 1 with two dashed level lines each. Left: four dots at minus 1, minus one third, one "
       "third and 1 lie on the dashed lines by turns, and the curve goes below the lower line. A square marks its lowest point near 0.56. Right: "
       "the dots are at minus 1, minus one third, 0.56 and 1, and the dashed lines are farther apart. The curve goes a "
       "little above the upper line, with a square at its top near minus 0.44.")


@figure("n23-chba-exchange", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def exchange(left, right):
    for c, co, xs, new in ((left, C1, FIRST, X1), (right, C2, SECOND, X2)):
        c.axes(-1.08, 1.02, -5.8, 5.78, xlabel="x", ylabel="10^{-2}", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-4, -2, 0, 2, 4],
               over=0.12, zero="", origin=(-1.08, -5.8))
        c.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
        for s in (-1, 1):
            c.segment((-1, 100 * s * co[3]), (1, 100 * s * co[3]), color="muted", width=0.6, dash="dashed")
        c.function(lambda x, co=co: 100 * error(co, x), -1, 1, n=300, color="series1", width=1.3)
        c.points([(x, 100 * error(co, x)) for x in xs], color="series1", r=1.9)
        y = 100 * error(co, new)
        c.path([(new - 0.032, y - 0.26), (new + 0.032, y - 0.26), (new + 0.032, y + 0.26), (new - 0.032, y + 0.26)], closed=True,
               color="series2", fill="series2", width=0.4)
