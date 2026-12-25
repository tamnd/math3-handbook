"""P5, Chapter 4, fig:aepr-ball. The exponent of the size of a ball in the words of n bits, against the radius an.

The program adds binomial coefficients as whole numbers. It checks the bound of the corollary for a at most 1/2, and
the exact size 2^464.6 for n = 1000 and a = 0.1.
"""

import math

from mhb.figlib import FULL, figure


def h(a):
    return 0.0 if a in (0, 1) else -a * math.log2(a) - (1 - a) * math.log2(1 - a)


def exponents(n):
    size, out = 0, []
    for r in range(n + 1):
        size += math.comb(n, r)
        out.append(math.log2(size) / n)
    return out


E = {n: exponents(n) for n in (20, 100, 1000)}
for n, e in E.items():
    assert all(e[r] <= h(r / n) + 1e-12 for r in range(n // 2 + 1))
assert abs(1000 * E[1000][100] - 464.6) < 0.02
assert E[20][10] > 0.95 and all(E[n][n] == 1 for n in E)
STEPS = [(r / 20 + s, E[20][r]) for r in range(20) for s in (0, 0.05)] + [(1, 1)]

ALT = ("A graph with a from 0 to 1 on the horizontal axis and the exponent from 0 to 1 on the vertical one. The upper "
       "curve is h(a), which rises from 0 to 1 at a = 0.5 and ends there. A dashed curve for n = 1000 lies just below "
       "it, and a curve for n = 100 is a little lower. The steps for n = 20 are the lowest. To the right of 0.5 the curves "
       "stay close to the height 1.")


@figure("p5-aepr-ball", size=(FULL, 2.6), aspect="auto", alt=ALT)
def ball(c):
    c.axes(0, 1, 0, 1, xlabel="a", ylabel="", xticks=[0.1, 0.25, 0.5, 0.75, 1], yticks=[0.469, 1], over=0.04)
    c.curve(STEPS, color="muted", width=0.8)
    c.curve([(r / 100, y) for r, y in enumerate(E[100])], color="ink", width=0.8)
    c.curve([(r / 1000, E[1000][r]) for r in range(0, 1001, 4)], color="accent", width=0.8, dash="dashed")
    c.curve([(i / 400, h(i / 400)) for i in range(201)], color="accent", width=1.2)
    c.label((0.2, 0.80), "h(a)", pos="above left", color="accent")
    c.label((0.31, E[20][6] - 0.01), "n = 20", pos="below right", size="footnotesize", color="muted")
