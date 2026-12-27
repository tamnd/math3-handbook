"""P7, Chapter 5, fig:mzes-wrong-model. (a) The density 4x exp(-2x) of the gamma law with the shape 2 and the mean 1, and the
density exp(-x). (b) The relative entropy from this gamma law to the exponential law with the mean t. The entropy of the gamma
law is computed by a sum over a fine grid and compared with the closed form ln 4 + E ln X - 2.
"""

import math

from mhb.figlib import FULL, figure

# E ln X for the shape 2 and the rate 2 is (1 - Euler's constant) - ln 2.
ELOG = 1 - 0.5772156649015329 - math.log(2)
PLOGP = math.log(4) + ELOG - 2


def gamma(x):
    return 4 * x * math.exp(-2 * x)


def entropy(t):
    return PLOGP + math.log(t) + 1 / t


STEP = 1e-3
GRID = [(i + 0.5) * STEP for i in range(20000)]
assert abs(sum(gamma(x) * STEP for x in GRID) - 1) < 1e-5
for s in (0.5, 1.0, 2.0):
    direct = sum(gamma(x) * (math.log(gamma(x)) + math.log(s) + x / s) * STEP for x in GRID)
    assert abs(direct - entropy(s)) < 1e-5
assert abs(entropy(1) - 0.116) < 5e-4 and all(entropy(0.4 + 0.01 * i) >= entropy(1) for i in range(300))

ALT = ("(a) A solid curve that starts at 0, has its top 0.74 at x = 0.5 and falls, and a dashed curve that falls from 1. They cross "
       "twice. (b) A curve that falls steeply to its lowest point 0.116 at the mean 1 and then rises slowly.")


@figure("p7-mzes-wrong-model", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def wrong_model(a, b):
    a.axes(0, 4, 0, 1.05, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.25, zero="0")
    a.curve([(0.04 * i, gamma(0.04 * i)) for i in range(101)])
    a.curve([(0.04 * i, math.exp(-0.04 * i)) for i in range(101)], color="ink", dash="dashed", width=0.9)
    a.caption = "two densities with the mean 1"
    b.axes(0.3, 3, 0, 0.85, xlabel="\\theta", ylabel="", xticks=[1, 2, 3], yticks=[0.116, 0.4, 0.8], over=0.18, zero="",
           origin=(0.3, 0))
    b.curve([(0.42 + 0.02 * i, entropy(0.42 + 0.02 * i)) for i in range(130)])
    b.helper((0.3, entropy(1)), (1, entropy(1)))
    b.helper((1, 0), (1, entropy(1)))
    b.point((1, entropy(1)))
    b.caption = "the relative entropy"
