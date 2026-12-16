"""D2, Chapter 6, fig:tfm-growth. log_2 a_n against n for three constraints, with lines of slope log_2 rho.

The method: the program counts the words with no 11 and with no 111 by their automata, and the tilings of the 3 by n
strip by the recurrence t_n = 4 t_(n-2) - t_(n-4) at even n, which it checks against a direct count of tilings for n
up to 8. It finds rho as the largest root of x^2 - x - 1, x^3 - x^2 - x - 1 and, per column, the square root of
2 + sqrt(3), and draws each line through the last point with the slope log_2 rho, about 0.694, 0.879 and 0.950.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure  # noqa: E402
from tfmkit import tilings  # noqa: E402

NMAX = 20


def no_run(k, n):
    """The words of length n in 0 and 1 with no k adjacent ones, by the state = ones at the end."""
    v = [1] + [0] * (k - 1)
    out = [1]
    for _ in range(n):
        w = [0] * k
        for j, x in enumerate(v):
            w[0] += x
            if j + 1 < k:
                w[j + 1] += x
        v = w
        out.append(sum(v))
    return out


A2, A3 = no_run(2, NMAX), no_run(3, NMAX)
assert A2[:6] == [1, 2, 3, 5, 8, 13] and A3[:6] == [1, 2, 4, 7, 13, 24]
T = {0: 1, 2: 3}
for n in range(4, NMAX + 1, 2):
    T[n] = 4 * T[n - 2] - T[n - 4]
assert all(len(tilings(3, n)) == T[n] for n in range(0, 9, 2))
rho = [max(np.roots([1, -1, -1]).real), max(np.roots([1, -1, -1, -1]).real), math.sqrt(2 + math.sqrt(3))]
slopes = [math.log2(r) for r in rho]
assert [round(s, 3) for s in slopes] == [0.694, 0.879, 0.95]

ALT = ("Axes with n from 0 to 20 and log base 2 of the count from 0 to 20. Three coloured families of points: the "
       "words with no two adjacent ones, the words with no three adjacent ones, and the tilings of the 3 by n strip "
       "at even n. Each family lies close to a dashed line, with slopes about 0.694, 0.879 and 0.950.")

SERIES = [
    ("series1", {n: A2[n] for n in range(NMAX + 1)}, slopes[0], r"\text{no } 11"),
    ("series2", {n: A3[n] for n in range(NMAX + 1)}, slopes[1], r"\text{no } 111"),
    ("series3", {n: T[n] for n in range(2, NMAX + 1, 2)}, slopes[2], r"3 \times n"),
]


@figure("d2-tfm-growth", size=(4.5, 2.6), alt=ALT)
def growth(c):
    sx, sy = 1.0, 1.0
    c.axes(0, NMAX + 0.5, 0, 20, xlabel="n", ylabel=r"\log_2 a_n", xticks=range(0, 21, 5), yticks=range(0, 21, 5))
    for col, data, s, name in SERIES:
        last = max(data)
        y1 = math.log2(data[last])
        x0 = max(0.0, last - y1 / s)
        c.segment((x0, y1 - s * (last - x0)), (last, y1), color=col, dash="dashed")
        for n, a in data.items():
            c.point((sx * n, sy * math.log2(a)), color=col, r=1.6)
        c.label((last, y1), name, pos="right", color=col, size="footnotesize")
