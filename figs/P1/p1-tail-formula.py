"""P1, Chapter 4, fig:exp-tail-formula. The mean as the area above the distribution function and below 1.

Panel (a): N is the toss of the first head with a fair coin, so P(N >= n) = 2^(1-n). Its distribution function is a
staircase, and the area between it and 1 is cut into columns of width 1 and heights P(N >= n), with the sum 2.
Panel (b): for the exponential law with the rate 1, the area between F(x) = 1 - e^(-x) and 1 is 1. The program
checks the sum of the columns and the area.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

COLS = 7
TAIL = [2.0 ** (1 - n) for n in range(1, 60)]
assert abs(sum(TAIL) - 2) < 1e-12 and sum(TAIL[:COLS]) > 1.98
X = (np.arange(400000) + 0.5) * 40 / 400000
assert abs(np.sum(np.exp(-X)) * 40 / 400000 - 1) < 1e-6

ALT = ("Two panels. (a) A rising staircase from 0 to 1 with steps at 1, 2, 3 and so on. The region between the "
       "staircase and the height 1 is shaded in columns of width 1 whose heights halve: 1, 1/2, 1/4 and so on. "
       "(b) The curve 1 minus e to the minus x rising toward 1, with the region between it and 1 shaded.")


def F(x):
    return 1 - math.exp(-x)


@figure("p1-tail-formula", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def tail(a, b):
    for n in range(1, COLS + 1):
        lo = 1 - TAIL[n - 1]
        a.polygon([(n - 1, lo), (n, lo), (n, 1), (n - 1, 1)], fill=tint("accent", 0.85 - 0.12 * (n % 2)),
                  color="white", width=0.4)
    a.axes(0, COLS, 0, 1.15, xlabel="x", ylabel="", xticks=list(range(1, COLS + 1)), yticks=[0.5, 1])
    a.helper((0, 1), (COLS + 0.2, 1))
    a.segment((0, 0), (1, 0), color="accent", width=style.CURVE)
    for n in range(1, COLS + 1):
        y = 1 - 2.0 ** (-n)
        a.segment((n, y), (n + 1 if n < COLS else COLS + 0.2, y), color="accent", width=style.CURVE)
        a.point((n, y), color="accent", r=1.3)
    a.label((0.5, 0.5), "1", pos="center", size="scriptsize")
    a.label((1.5, 0.75), r"\tfrac12", pos="center", size="scriptsize")
    a.label((2.5, 0.875), r"\tfrac14", pos="center", size="scriptsize")
    a.caption = r"$\sum_n \mathbb{P}(N \ge n) = 2$"
    xs = np.linspace(0, 6, 150)
    b.region([(x, F(x)) for x in xs] + [(6, 1), (0, 1)], k=0.75)
    b.axes(0, 6, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1])
    b.helper((0, 1), (6.2, 1))
    b.function(F, 0, 6.2, color="accent", width=style.CURVE)
    b.label((3, F(3)), "1 - e^{-x}", pos="below right", size="footnotesize")
    b.caption = r"$\int_0^\infty \mathbb{P}(X > x) \, dx = 1$"
