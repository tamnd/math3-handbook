"""P7, Chapter 4, fig:umpt-error-sum. The densities p and q of the mean of 100 values from N(0, 1) and from N(0.2, 1), their
overlap, and the root of their product. The program checks both areas by a sum.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

S = 0.1


def density(x, m):
    return math.exp(-((x - m) / S) ** 2 / 2) / (S * math.sqrt(2 * math.pi))


GRID = np.linspace(-1, 1.2, 22001)
P = np.array([density(x, 0) for x in GRID])
Q = np.array([density(x, 0.2) for x in GRID])
STEP = GRID[1] - GRID[0]
assert abs(np.minimum(P, Q).sum() * STEP - 0.3173) < 5e-5
assert abs(np.sqrt(P * Q).sum() * STEP - 0.6065) < 5e-5

ALT = ("Two bell curves with the height 4, a solid one with its top at 0 and a dashed one with its top at 0.2. They cross at 0.1, "
       "and the area below both is tinted. A dotted bell with its top 2.4 at 0.1 lies above the tinted area.")


@figure("p7-umpt-error-sum", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def error_sum(c):
    xs = [float(x) for x in np.linspace(-0.33, 0.53, 173)]
    c.region([(xs[0], 0)] + [(x, min(density(x, 0), density(x, 0.2))) for x in xs] + [(xs[-1], 0)], k=0.75)
    c.axes(-0.35, 0.55, 0, 4.2, xlabel="x", ylabel="", xticks=[0.1, 0.2], yticks=[2], over=0.03)
    c.curve([(x, density(x, 0)) for x in xs])
    c.curve([(x, density(x, 0.2)) for x in xs], color="ink", dash="dashed")
    c.curve([(x, math.sqrt(density(x, 0) * density(x, 0.2))) for x in xs], color="ink", dash="dotted")
    c.label((-0.08, density(-0.08, 0)), "p", pos="left", color="accent")
    c.label((0.28, density(0.28, 0.2)), "q", pos="right")
    c.label((-0.04, math.sqrt(density(-0.04, 0) * density(-0.04, 0.2))), "\\sqrt{pq}", pos="above left", size="footnotesize")
