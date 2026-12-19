"""P3, Chapter 7, fig:lind-array. Three triangular arrays: the standardized cycle count and the largest share.

Panel (a) draws the distribution function of (K_n - H_n)/s_n for the number K_n of cycles of a random permutation,
with n = 10 and n = 1000, from the exact law, against Phi (dashed). Panel (b) draws the largest share
max_k sigma_{n,k}^2 of the variance against log10 n for three arrays of ex:lind-shares: the cycles, where it is
1/(4 s_n^2), the signs with a_k = k, where it is 6n/((n + 1)(2n + 1)), and the array with one heavy term, where it
is 3/4. The program checks the values 0.181 and 0.043 for the cycles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def cycle_law(n, size=60):
    p = np.zeros(size)
    p[0] = 1.0
    for k in range(1, n + 1):
        q = 1.0 / k
        p[1:] = p[1:] * (1 - q) + p[:-1] * q
        p[0] *= 1 - q
    return p


def spread(n):
    k = np.arange(1, n + 1, dtype=float)
    return float(np.sum(1 / k)), math.sqrt(float(np.sum(1 / k - 1 / k**2)))


def steps(n, x0=-3.0, x1=3.0):
    p = cycle_law(n)
    h, s = spread(n)
    pts, f = [], 0.0
    for k, q in enumerate(p):
        x = (k - h) / s
        if x > x1:
            break
        if x >= x0:
            pts.append((x, f))
        f += q
        if x >= x0:
            pts.append((x, f))
    return [(x0, pts[0][1])] + pts + [(x1, pts[-1][1])]


LOGS = [1 + j / 4 for j in range(17)]
CYC = [1 / (4 * spread(round(10**lg))[1] ** 2) for lg in LOGS]
SIG = [6 * n / ((n + 1) * (2 * n + 1)) for n in (round(10**lg) for lg in LOGS)]
assert round(CYC[0], 3) == 0.181 and round(CYC[8], 3) == 0.043
assert abs(SIG[0] - 60 / 231) < 1e-12

ALT = ("Two panels. (a) Two staircases against a dashed S-shaped curve over -3 to 3: the staircase for n = 10 has "
       "large steps, and the one for n = 1000 has smaller steps that stay closer to the curve. (b) Three rows of "
       "points against log10 n from 1 to 5: the share for the cycles falls slowly from 0.18, the share for the "
       "weighted signs falls fast from 0.26, and the share for the heavy array stays at 0.75.")


@figure("p3-lind-array", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def array(a, b):
    a.axes(-3, 3, 0, 1.05, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0), over=0.05)
    a.function(Phi, -3, 3, n=301, color="ink", width=0.7, dash="dashed")
    for n, col in ((10, "series1"), (1000, "series2")):
        a.polyline(steps(n), color=col, width=0.8)
    a.label((-1.2, 0.27), r"n = 10", pos="left", size="footnotesize", color="series1")
    a.label((0.9, 0.62), r"n = 1000", pos="right", size="footnotesize", color="series2")
    a.caption = r"$(K_n - H_n)/s_n$"
    b.axes(0.8, 5.2, 0, 0.85, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.25, 0.5, 0.75],
           origin=(0.8, 0), over=0.05)
    for lg, c, s in zip(LOGS, CYC, SIG):
        b.point((lg, c), color="series1", r=1.2)
        b.point((lg, s), color="series2", r=1.2, hollow=True)
        b.point((lg, 0.75), color="series3", r=1.2)
    b.label((3, 0.75), r"\text{heavy}", pos="below", size="footnotesize", color="series3")
    b.label((3.5, CYC[10]), r"\text{cycles}", pos="above", size="footnotesize", color="series1")
    b.label((1.1, 0.27), r"a_k = k", pos="right", size="footnotesize", color="series2")
    b.caption = "the largest share"
