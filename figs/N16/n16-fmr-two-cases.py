"""N16, Chapter 11, fig:fmr-two-cases. The measure of the triple returns for a rotation and for a Markov shift.

The rules, fixed before the run: the rotation by sqrt(2) - 1 with A = [0, 0.1) and the times 1 to 60, and the Markov
shift with the states 0 and 1, the stationary weight 0.1 of the state 1 and the second eigenvalue 1/2, with the times
1 to 20. The program asserts both formulas (the first by an exact count of intervals, the second by powers of the
matrix) and the two limits 0.005 and 0.001.
"""

import math

from mhb.figlib import FULL, figure

ALPHA = math.sqrt(2) - 1
D = 0.1


def near(t):
    return abs(t - round(t))


def c(t):
    return max(0.0, D - 2 * near(t))


def overlap(t):
    """The length of [0, D) cut with its translates by -t and -2t on the circle, from the ends of the intervals."""
    total = 0.0
    for i in range(-2, 3):
        for j in range(-2, 3):
            lo = max(0.0, i - t % 1, j - (2 * t) % 1)
            hi = min(D, i - t % 1 + D, j - (2 * t) % 1 + D)
            total += max(0.0, hi - lo)
    return total


ROT = [(n, c(n * ALPHA)) for n in range(1, 61)]
assert all(abs(v - overlap(n * ALPHA)) < 1e-9 for n, v in ROT)
MEAN = sum(c(n * ALPHA) for n in range(10 ** 5)) / 10 ** 5
assert abs(MEAN - 0.005) < 1e-5
P = [[0.95, 0.05], [0.45, 0.55]]          # rows: from 0, from 1
assert abs(0.9 * P[0][1] + 0.1 * P[1][1] - 0.1) < 1e-12
Q, MAR = [[1.0, 0.0], [0.0, 1.0]], []
for n in range(1, 21):
    Q = [[sum(Q[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    v = 0.1 * Q[1][1] ** 2
    assert abs(v - 0.1 * (0.1 + 0.9 * 0.5 ** n) ** 2) < 1e-12
    MAR.append((n, v))
assert abs(MAR[-1][1] - 0.001) < 1e-6

ALT = ("Two panels with a vertical line and a dot for each time n. Left, for n from 1 to 60, most values are 0, and a "
       "few are up to 0.076, with no end. A dashed line is at 0.005. Right, for n from 1 to 20, the values fall fast "
       "from 0.030 to a dashed line at 0.001.")


@figure("n16-fmr-two-cases", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def two_cases(left, right):
    for p, data, top, ticks, names, last, limit in (
            (left, ROT, 0.085, [0.04, 0.08], ["0.04", "0.08"], 60, 0.005),
            (right, MAR, 0.034, [0.01, 0.02, 0.03], ["0.01", "0.02", "0.03"], 20, 0.001)):
        p.axes(0, last * 1.05, 0, top, xlabel="n", ylabel="", xticks=[last / 2, last],
               xticklabels=[str(last // 2), str(last)], yticks=ticks, yticklabels=names, over=0.0)
        for n, v in data:
            if v > 0:
                p.segment((n, 0), (n, v), color="accent", width=0.8)
            p.point((n, v), color="accent", r=1.2)
        p.segment((0, limit), (last, limit), color="ink", width=0.8, dash="dashed")
