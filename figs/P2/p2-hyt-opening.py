"""P2, Chapter 6, fig:hyt-opening (index.md). The law of a test statistic under the null and under an alternative.

Z is N(0, 1) under the null and N(2.5, 1) under the alternative. The test rejects when Z > 1.645. The area of the null
density right of 1.645 is the size 0.05; the area of the alternative density left of it is the chance 0.196 of
missing the alternative. The densities are drawn 10 times higher, as the vertical axis has no scale. The program
asserts both areas.
"""

import math

from mhb.figlib import FULL, figure, style

C, SHIFT = 1.6448536, 2.5


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


assert abs((1 - Phi(C)) - 0.05) < 1e-6
assert round(Phi(C - SHIFT), 3) == 0.196

ALT = ("Two bell curves on one axis, the left one centred at 0 for the null hypothesis and the right one centred at 2.5 "
       "for the alternative. A vertical line at 1.645 splits the axis. The right tail of the left curve is shaded and "
       "labelled 0.05; the left tail of the right curve is shaded lighter and labelled 0.196.")


@figure("p2-hyt-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(a):
    a.axes(-3.2, 6, 0, 4.6, xlabel="z", ylabel="", xticks=[0, C, SHIFT, 6], xticklabels=["0", "1.645", "2.5", "6"],
           yticks=(), origin=(-3.2, 0), zero="", over=0.4)
    n = 80
    xs = [C + i * (6 - C) / n for i in range(n + 1)]
    a.region([(x, 0) for x in xs] + [(x, 10 * phi(x)) for x in reversed(xs)], color="accent", k=style.REGION_STRONG)
    xs = [-3.2 + i * (C + 3.2) / n for i in range(n + 1)]
    a.region([(x, 0) for x in xs] + [(x, 10 * phi(x - SHIFT)) for x in reversed(xs)], color="muted", k=style.REGION)
    a.function(lambda x: 10 * phi(x), -3.2, 6, n=300, color="ink", width=style.CURVE)
    a.function(lambda x: 10 * phi(x - SHIFT), -3.2, 6, n=300, color="accent", width=style.CURVE)
    a.segment((C, 0), (C, 4.4), color="ink", width=style.VECTOR, dash="dashed")
    a.label((0, 4.0), r"\text{null}", pos="above", size="footnotesize")
    a.label((3.6, 3.3), r"\text{alternative}", pos="right", size="footnotesize", color="accent")
    a.label((2.5, 0.35), "0.05", pos="right", size="footnotesize", color="accent")
    a.label((1.2, 0.5), "0.196", pos="left", size="footnotesize")
    a.label((C, 4.4), r"\text{reject} \to", pos="right", size="footnotesize")
