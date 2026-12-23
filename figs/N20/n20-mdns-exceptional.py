"""N20, Chapter 5, fig:mdns-exceptional. Three bounds for the exceptional directions of a set of dimension log 4/log 3.

The program checks the order of the bounds, where the sharp bound begins, and the common value of two bounds at u = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ALPHA = math.log(4) / math.log(3)


def older(u):
    return max(u + 1 - ALPHA, 0.0)


def sharp(u):
    return max(2 * u - ALPHA, 0.0)


for u in np.linspace(0, 1, 501):
    assert sharp(u) <= older(u) + 1e-12 and older(u) <= u + 1e-12
assert abs(ALPHA / 2 - 0.6309) < 5e-5 and abs(sharp(1) - 0.7381) < 5e-5 and math.isclose(sharp(1), older(1))
ALT = ("Three graphs over u from 0 to 1. The highest is the straight line u of Kaufman. The second is 0 up to 0.26 and then rises with "
       "slope 1. The third, the sharp bound, is 0 up to 0.63 and then rises with slope 2. It meets the second at u = 1 at the height 0.738.")


@figure("n20-mdns-exceptional", size=(FULL * 0.78, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="u", ylabel="", xticks=[ALPHA - 1, ALPHA / 2, 1], xticklabels=["0.2619", "0.6309", "1"],
           yticks=[2 - ALPHA, 1], yticklabels=["0.7381", "1"], over=0.08)
    c.segment((0, 2 - ALPHA), (1, 2 - ALPHA), color="light", width=0.5, dash="dashed")
    c.segment((1, 0), (1, 1), color="light", width=0.5, dash="dashed")
    c.path([(0, 0), (1, 1)], color="ink", width=1.1)
    c.path([(0, 0), (ALPHA - 1, 0), (1, 2 - ALPHA)], color="series2", width=1.2)
    c.path([(0, 0), (ALPHA / 2, 0), (1, 2 - ALPHA)], color="series1", width=1.8)
    c.label((0.5, 0.5), "u", pos="above left", gap=4)
    c.label((1, 0.93), r"u + 1 - \dim_H A", pos="right", color="series2", gap=6)
    c.label((1, 0.55), r"2u - \dim_H A", pos="right", color="series1", gap=6)
