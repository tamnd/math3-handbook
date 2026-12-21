"""N8, Chapter 2, fig:fejr-gibbs. The partial sums S_9 w, S_99 w and S_999 w of the square wave near the jump.

By thm:fejr-gibbs the peak of S_N w on (0, pi) is at pi/(N + 1), with the heights 1.18233, 1.17901 and 1.17898 for
N = 9, 99 and 999. In the variable u = (N + 1) theta / pi the sums approach (2/pi) Si(pi u), whose peak at u = 1 is
(2/pi) Si(pi) = 1.17898. The program finds each peak on a fine grid, computes Si by Simpson's rule, and checks that
S_999 w is within 0.002 of the limit curve for u in [0, 4].
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi


def S(n, x):
    k = np.arange(1, n + 1, 2)
    return float(4 / PI * np.sum(np.sin(k * x) / k))


def Si(x, m=2000):
    if x == 0:
        return 0.0
    h = x / m
    t = np.linspace(0, x, m + 1)
    f = np.where(t == 0, 1.0, np.sin(t) / np.where(t == 0, 1, t))
    return float(h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum()))


LIM = 2 / PI * Si(PI)
assert round(LIM, 5) == 1.17898
for n, want in ((9, 1.18233), (99, 1.17901), (999, 1.17898)):
    xp = PI / (n + 1)
    xs = np.linspace(0.2 * xp, 3 * xp, 4001)
    xm = max(xs, key=lambda x: S(n, x))
    assert abs(xm - xp) < 2e-3 * xp and round(S(n, xp), 5) == want
for u in np.linspace(0.05, 4, 80):
    assert abs(S(999, PI * u / 1000) - 2 / PI * Si(PI * u)) < 0.002

ALT = ("Two panels. Left: on the interval from 0 to 0.8, the partial sums S_9, S_99 and S_999 of the square wave rise "
       "from 0 past 1 to peaks marked by dots at heights 1.18233, 1.17901 and 1.17898, each nearer to 0 than the "
       "last. Right: the same sums against u = (N + 1) theta / pi, where all three peaks sit at u = 1 and the curves "
       "lie close to a dashed limit curve (2/pi) Si(pi u).")


@figure("n8-fejr-gibbs", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def gibbs(left, right):
    sums = ((9, "series1", "dashed"), (99, "series2", "dotted"), (999, "series3", "solid"))
    left.axes(0, 0.8, 0, 1.35, xlabel=r"\theta", ylabel="", xticks=[0.4, 0.8], yticks=[1], over=0.04)
    left.segment((0, 1), (0.8, 1), color="muted", width=0.5, dash="dashed")
    for n, col, dash in sums:
        left.function(lambda x, n=n: S(n, x), 0, 0.8, n=1600 if n == 999 else 400, color=col, width=0.8, dash=dash)
        left.point((PI / (n + 1), S(n, PI / (n + 1))), r=1.4, color=col)
    left.label((PI / 10, S(9, PI / 10)), "S_9 w", pos="above right", size="scriptsize", color="series1", gap=3)
    left.label((0.5, 1), "1", pos="below", size="scriptsize", color="muted", gap=2)
    left.caption = r"$S_N w$ against $\theta$"
    right.axes(0, 4.2, 0, 1.35, xlabel="u", ylabel="", xticks=[1, 2, 3, 4], yticks=[1], over=0.2)
    right.function(lambda u: 2 / PI * Si(PI * u, 400), 0, 4.2, n=200, color="ink", width=0.6, dash="dashed")
    for n, col, dash in sums:
        right.function(lambda u, n=n: S(n, PI * u / (n + 1)), 0, 4.2, n=300, color=col, width=0.8, dash=dash)
    right.label((2.5, 2 / PI * Si(2.5 * PI)), r"\tfrac{2}{\pi} \operatorname{Si}(\pi u)", pos="below",
                size="scriptsize", gap=6)
    right.caption = r"$S_N w$ against $u = (N + 1) \theta / \pi$"
