"""P5, Chapter 8, fig:cnvs-strong. The bound of the strong converse for the noise 0.1 and three lengths.

For each rate the program takes the least value of 2^(-n (R - C - d)) + V/(n d^2) over a fine grid of d, and 1 if this
is above 1. It checks the table of the chapter.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

E = 0.1
C = 1 + E * math.log2(E) + (1 - E) * math.log2(1 - E)
V = E * (1 - E) * math.log2((1 - E) / E) ** 2
assert math.isclose(C, 0.531, abs_tol=5e-4) and math.isclose(V, 0.904, abs_tol=5e-4)


def bound(n, rate):
    if rate <= C:
        return 1.0
    d = (rate - C) * np.linspace(0.0005, 1, 4000)
    return min(1.0, float(np.min(np.exp2(-n * (rate - C - d)) + V / (n * d**2))))


TABLE = {(100, 0.75): 0.343, (1000, 0.6): 0.243, (1000, 0.75): 0.0214, (10000, 0.6): 0.0199, (10000, 0.75): 0.0020,
         (100000, 0.6): 0.0020, (100000, 0.75): 0.0002}
for (n, rate), value in TABLE.items():               # the table is rounded up in its last digit
    assert 0 <= value - bound(n, rate) < (1e-3 if value > 0.1 else 1e-4), (n, rate, bound(n, rate))
assert bound(100, 0.6) == 1
RATES = np.concatenate([np.linspace(0.5, C, 8), C + (0.7 - C) * np.linspace(0, 1, 240) ** 2])

ALT = ("Three falling graphs over the rate from 0.5 to 0.7, and a dashed vertical line at the capacity 0.531. Each "
       "graph is 1 up to a rate above the capacity and then falls to nearly 0. The thin graph "
       "for the length 1000 falls slowly and begins to fall near 0.57. The graph for 10000 is steeper, and the thick "
       "graph for 100000 is close to the dashed line.")


@figure("p5-cnvs-strong", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def strong(c):
    c.axes(0.5, 0.7, 0, 1.05, xlabel="R", ylabel="", xticks=[0.5, 0.55, 0.6, 0.65, 0.7], yticks=[0.5, 1],
           origin=(0.5, 0), over=0.01, zero="")
    c.segment((C, 0), (C, 1.05), color="ink", width=0.8, dash="dashed")
    for n, width in ((1000, 0.8), (10000, 1.2), (100000, 1.6)):
        c.curve([(r, bound(n, r)) for r in RATES], width=width)
    c.label((0.6, bound(1000, 0.6)), "n = 1000", pos="above right", size="footnotesize", gap=4)
    c.label((0.5462, bound(10000, 0.5462)), "10000", pos="right", size="footnotesize", gap=5)
