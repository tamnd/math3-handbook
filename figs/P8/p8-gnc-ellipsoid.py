"""P8, Chapter 12, fig:gnc-ellipsoid. The width of the ellipsoid with half-axes 1 / sqrt(i) and two other numbers.

The width is the mean of (sum of g_i^2 / i)^(1/2). The program takes 400 samples with a fixed seed. It checks that the
width is between sqrt(2/pi) and 1 times (sum of 1 / i)^(1/2), and compares the growth with 0.147 log n, the lower bound
for the entropy integral from Chapter 10.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)
EXP = [1 + k / 2 for k in range(11)]
SIZES = [round(10**e) for e in EXP]
WEIGHT = 1 / np.arange(1, SIZES[-1] + 1)
ROOT = np.sqrt(np.cumsum(WEIGHT))[np.array(SIZES) - 1]
total = np.zeros(len(SIZES))
for _ in range(400):
    total += np.sqrt(np.cumsum(rng.standard_normal(SIZES[-1]) ** 2 * WEIGHT))[np.array(SIZES) - 1]
WIDTH = total / 400
assert np.all(WIDTH > math.sqrt(2 / math.pi) * ROOT) and np.all(WIDTH < 1.02 * ROOT)
assert np.allclose(WIDTH[::2], [1.667, 2.259, 2.717, 3.115, 3.469, 3.80], atol=0.08)
LOG = 0.147 * np.log(SIZES)

ALT = ("Three rising curves over n from 10 to one million, all with the value 1 at the left. The solid one with dots and "
       "the dashed one are near each other and reach about 2.2. The dotted one is a straight line and reaches 6.")


@figure("p8-gnc-ellipsoid", size=(0.8 * FULL, 1.85), aspect="auto", alt=ALT)
def ellipsoid(c):
    c.axes(1, 6, 0, 6.2, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[1, 2, 3, 4, 5, 6], origin=(1, 0),
           over=0.15, zero="")
    c.curve([(e, float(v)) for e, v in zip(EXP, LOG / LOG[0])], color="ink", width=1.0, dash="dotted")
    c.curve([(e, float(v)) for e, v in zip(EXP, ROOT / ROOT[0])], color="ink", width=1.0, dash="dashed")
    line = [(e, float(v)) for e, v in zip(EXP, WIDTH / WIDTH[0])]
    c.curve(line, color="accent", width=1.2)
    c.points(line, color="accent", r=1.5)
