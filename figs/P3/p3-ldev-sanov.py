"""P3, Chapter 8, fig:ldev-sanov. The empirical law of a fair die, and the exponent of P(S_n >= 4n).

Panel (a) draws the fractions of the faces 1, ..., 6 in 20 runs of each length n = 30, 300 and 3000 (numpy seed 8),
joined by lines, with the dashed line 1/6. Panel (b) computes the law of the sum S_n of n dice exactly, by repeated
convolution in floating point, and draws -(1/n) log P(S_n >= 4n) for n = 10, 20, ..., 1000 against the limit
H = 0.043253, the relative entropy of the die tilted to the mean 4. The program finds the tilt by bisection, checks
theta = 0.174629 and H = 0.043253, and checks that the exponent decreases towards H and lies above it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LENGTHS = ((30, "series1"), (300, "series2"), (3000, "series3"))
RUNS = 20
rng = np.random.default_rng(8)
FRACS = {n: [np.bincount(rng.integers(1, 7, size=n), minlength=7)[1:] / n for _ in range(RUNS)] for n, _ in LENGTHS}
SPREAD = {n: max(abs(f - 1 / 6).max() for f in FRACS[n]) for n, _ in LENGTHS}
assert SPREAD[30] > SPREAD[300] > SPREAD[3000] and SPREAD[3000] < 0.03


def tilt(t):
    w = np.exp(t * np.arange(1, 7))
    return w / w.sum()


lo, hi = 0.0, 1.0
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if tilt(mid) @ np.arange(1, 7) < 4 else (lo, mid)
THETA = (lo + hi) / 2
H = float(np.sum(tilt(THETA) * np.log(6 * tilt(THETA))))
assert abs(THETA - 0.174629) < 1e-6 and abs(H - 0.043253) < 1e-6

law = np.ones(1)
NS, EXPS = [], []
for n in range(1, 1001):
    law = np.convolve(law, np.ones(6) / 6)
    if n % 10 == 0:
        NS.append(n)
        EXPS.append(-math.log(law[3 * n:].sum()) / n)
assert all(e > H for e in EXPS) and all(a > b for a, b in zip(EXPS, EXPS[1:]))
assert abs(EXPS[0] - 0.15849) < 1e-4 and abs(EXPS[-1] - 0.04631) < 1e-4

ALT = ("Two panels. (a) Sixty broken lines over the faces 1 to 6: the lines for n = 30 swing between about 0.05 and "
       "0.3, the lines for n = 300 stay near 1/6, and the lines for n = 3000 nearly lie on the dashed line 1/6. (b) "
       "Dots that fall from about 0.16 at n = 10 to about 0.046 at n = 1000 and approach a horizontal line at "
       "0.043 from above.")


@figure("p3-ldev-sanov", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def sanov(a, b):
    a.axes(0.6, 6.4, 0, 0.42, xlabel="a", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.1, 0.2, 0.3],
           origin=(0.6, 0), over=0.0)
    for n, col in LENGTHS:
        for f in FRACS[n]:
            a.polyline(list(zip(range(1, 7), f)), color=col, width=0.4)
    a.segment((0.6, 1 / 6), (6.4, 1 / 6), color="ink", width=0.6, dash="dashed")
    for (n, col), x in zip(LENGTHS, (1.6, 3.5, 5.4)):
        a.label((x, 0.39), f"n = {n}", size="footnotesize", color=col)
    a.caption = r"the fractions of the faces"
    b.axes(0, 1040, 0, 0.17, xlabel="n", ylabel="", xticks=[250, 500, 750, 1000], yticks=[0.05, 0.1, 0.15],
           origin=(0, 0), over=0.0)
    b.segment((0, H), (1000, H), color="series2", width=0.8)
    for n, e in zip(NS, EXPS):
        b.point((n, e), color="series1", r=1.1)
    b.label((1000, H), r"0.043253", pos="below left", size="footnotesize", color="series2")
    b.caption = r"$-\frac1n \log \mathbb{P}(S_n \ge 4n)$"
