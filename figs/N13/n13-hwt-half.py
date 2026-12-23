"""N13, Chapter 9, fig:hwt-half. The product of the means of |x|^(1/2) and |x|^(-1/2) over [-s, 1] against s.

The program checks the two forms of eq:hwt-half, the largest value 3/2 at s = 7 - 4 sqrt 3 = 0.0718 and the value 4/3 at both ends.
"""

import math

from mhb.figlib import FULL, figure


def product(s):
    return 4 / 3 * (1 + s ** 1.5) * (1 + s ** 0.5) / (1 + s) ** 2


S0 = 7 - 4 * math.sqrt(3)
GRID = [(i / 400) ** 2 for i in range(401)]
for s in GRID:
    t = math.sqrt(s) / (1 + s)
    assert abs(product(s) - 4 / 3 * (1 + t - 2 * t * t)) < 1e-12 and product(s) <= 1.5 + 1e-12
assert abs(product(S0) - 1.5) < 1e-12 and f"{S0:.4f}" == "0.0718"
assert abs(product(0) - 4 / 3) < 1e-12 and abs(product(1) - 4 / 3) < 1e-12

ALT = ("A curve over s from 0 to 1. It starts at 4/3, rises steeply to its largest value 3/2 at s = 0.0718, and falls slowly back "
       "to 4/3 at s = 1.")


@figure("n13-hwt-half", size=(FULL * 0.78, 2.1), aspect="auto", alt=ALT)
def half(c):
    c.axes(0, 1, 1.25, 1.55, xlabel="s", ylabel="", xticks=[S0, 0.5, 1], xticklabels=["0.0718", "0.5", "1"], yticks=[4 / 3, 1.5],
           yticklabels=[r"\tfrac43", r"\tfrac32"], origin=(0, 1.25), zero="0", over=0.1)
    c.path([(0, 1.5), (S0, 1.5), (S0, 1.25)], color="muted", width=0.7, dash="dashed")
    c.path([(0, 4 / 3), (1, 4 / 3)], color="muted", width=0.7, dash="dashed")
    c.curve([(s, product(s)) for s in GRID], color="accent", width=1.4)
    c.point((S0, 1.5))
