"""P2, Chapter 1, fig:desc-kde (06-desc-density.md). Kernel estimates with the normal kernel.

Panel (a): the ten sleep differences of student1908 with h = 0.28, Silverman's value 0.9 min(s, IQR/1.34) n^{-1/5}
with the linear quartiles 1.05 and 1.7. The thin curves are the ten bumps K((x - x_i)/h)/(nh), each of height
0.14, and the thick curve is their sum. Panel (b): the 200 mixture values of fig:desc-histogram-bins (the same seed
and order of draws) with h_S / 4, h_S and 4 h_S, where h_S is Silverman's value 0.34, and the true density dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

SLEEP = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
N = 200
RNG = np.random.default_rng(1)
PICK = RNG.random(N) < 0.6
MIX = np.where(PICK, RNG.normal(0, 0.5, N), RNG.normal(2, 0.5, N))


def silverman(xs):
    s = xs.std(ddof=1)
    q1, q3 = np.quantile(xs, [0.25, 0.75])
    return 0.9 * min(s, (q3 - q1) / 1.34) * len(xs) ** -0.2


def kde(xs, h):
    c = 1 / (len(xs) * h * math.sqrt(2 * math.pi))
    return lambda x: float(c * np.exp(-((x - xs) / h) ** 2 / 2).sum())


def f(x):
    g = lambda m: math.exp(-((x - m) / 0.5) ** 2 / 2) / (0.5 * math.sqrt(2 * math.pi))
    return 0.6 * g(0) + 0.4 * g(2)


H_SLEEP = silverman(SLEEP)
assert abs(H_SLEEP - 0.28) < 0.005
BUMP = 1 / (10 * H_SLEEP * math.sqrt(2 * math.pi))
assert abs(BUMP - 0.14) < 0.005
H_MIX = silverman(MIX)
assert [round(H_MIX / 4, 2), round(H_MIX, 2), round(4 * H_MIX, 1)] == [0.09, 0.34, 1.4]

ALT = ("Two panels. (a) Over hours from -1 to 5.6, ten small bell-shaped bumps, two of them on top of each other at "
       "1.3, and their sum, a curve with a tall peak near 1.3 and a small separate bump at 4.6. (b) Over x from "
       "-1.5 to 4.5, three estimates of one two-peaked density: a ragged one, one close to the dashed true "
       "density, and a wide one with a single flat peak.")


@figure("p2-desc-kde", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def kernels(a, b):
    a.axes(-1, 5.6, 0, 0.8, xlabel="x", ylabel="", xticks=[0, 1, 2, 3, 4, 5], yticks=[0.2, 0.4, 0.6, 0.8],
           origin=(-1, 0), zero="", over=0.3)
    for x in SLEEP:
        bump = lambda t, x=x: BUMP * math.exp(-((t - x) / H_SLEEP) ** 2 / 2)
        a.function(bump, -1, 5.6, n=300, color="muted", width=style.CONSTR)
    a.function(kde(SLEEP, H_SLEEP), -1, 5.6, n=400, color="series1", width=style.CURVE)
    a.caption = r"$h = 0.28$"
    b.axes(-1.5, 4.5, 0, 0.8, xlabel="x", ylabel="", xticks=[0, 2, 4], yticks=[0.2, 0.4, 0.6, 0.8],
           origin=(-1.5, 0), zero="", over=0.3)
    b.function(f, -1.5, 4.5, n=300, color="ink", width=style.VECTOR, dash="dashed")
    b.function(kde(MIX, H_MIX / 4), -1.5, 4.5, n=600, color="series2", width=style.CONSTR)
    b.function(kde(MIX, H_MIX), -1.5, 4.5, n=300, color="series1", width=style.CURVE)
    b.function(kde(MIX, 4 * H_MIX), -1.5, 4.5, n=300, color="series3", width=style.VECTOR, dash="dash dot")
    b.label((3.2, kde(MIX, 4 * H_MIX)(3.2)), r"4h_S", pos="above right", size="footnotesize", color="series3")
    b.caption = r"$h_S / 4$, $h_S$ and $4 h_S$"
