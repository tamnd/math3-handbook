"""P3, Chapter 12, fig:mkv-kernel. The kernel of the AR(1) chain with a = 0.5 acting on points and on laws.

Panel (a) draws the normal densities P(x, .) of mean x/2 and variance 1 for x = -4, -2, 0, 2, 4. Panel (b) draws
the laws of X_n from X_0 = 3 for n = 1, 2, 4 and 8, normal of mean 3/2^n and variance (1 - 4^{-n}) 4/3, with
the stationary law of variance 4/3 dashed. No random numbers. The program checks that the law at n = 8 is within
0.01 of the stationary density at each grid point.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(-5, 5, 401)


def normal(m, v):
    return np.exp(-(X - m) ** 2 / (2 * v)) / np.sqrt(2 * np.pi * v)


STAT = normal(0, 4 / 3)
LAWS = {n: normal(3 / 2 ** n, (1 - 4.0 ** -n) * 4 / 3) for n in (1, 2, 4, 8)}
assert np.abs(LAWS[8] - STAT).max() < 0.01

ALT = ("Two panels of bell curves. (a) Five normal densities of the same width, centred at -2, -1, 0, 1 and 2, "
       "one for each starting point x. (b) Four densities that start narrow near 1.5 and move to the left and "
       "widen, until the last one lies on a dashed bell curve centred at 0.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mkv-kernel", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kernel(a, b):
    a.axes(-5, 5, 0, 0.45, xlabel="y", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.02,
           origin=(-5, 0), zero="")
    for i, x in enumerate((-4, -2, 0, 2, 4)):
        a.curve(list(zip(X.tolist(), normal(x / 2, 1).tolist())), color=SER[i], width=0.8)
    a.caption = r"$P(x, \cdot)$ for five points $x$"
    b.axes(-5, 5, 0, 0.45, xlabel="y", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.02,
           origin=(-5, 0), zero="")
    b.curve(list(zip(X.tolist(), STAT.tolist())), color="ink", width=0.9, dash="dashed")
    for i, n in enumerate((1, 2, 4, 8)):
        b.curve(list(zip(X.tolist(), LAWS[n].tolist())), color=SER[i], width=0.8)
    b.label((1.5, 0.41), r"n = 1", pos="right", size="scriptsize", color=SER[0])
    b.label((-1.6, 0.16), r"\pi", pos="left", size="scriptsize")
    b.caption = r"$\delta_3 P^n$ for $n = 1, 2, 4, 8$"
