"""P5, Chapter 10, fig:gchn-constellation. The density of the output for the levels from k fair signs, k = 1, 4, 16.

The levels are (2j - k) times 2/sqrt k with binomial weights, so the mean square is 4, and the noise power is 1. The
dashed curve is the normal density with the variance 5. The program checks the informations 0.9128, 1.1558, 1.1608.
"""

import math

from mhb.figlib import FULL, figure


def levels(k):
    return [((2 * j - k) * 2 / math.sqrt(k), math.comb(k, j) / 2 ** k) for j in range(k + 1)]


def phi(v, x):
    return math.exp(-x * x / (2 * v)) / math.sqrt(2 * math.pi * v)


def output(k, y):
    return sum(p * phi(1, y - x) for x, p in levels(k))


STEP = 0.02
GRID = [i * STEP for i in range(-900, 901)]
for k, value in ((1, 0.9128), (4, 1.1558), (16, 1.1608)):
    assert abs(sum(p * x * x for x, p in levels(k)) - 4) < 1e-12
    q = [output(k, y) for y in GRID]
    assert abs(-sum(v * math.log2(v) for v in q) * STEP - 0.5 * math.log2(2 * math.pi * math.e) - value) < 6e-5
assert abs(0.5 * math.log2(5) - 1.1610) < 5e-5

ALT = ("Three panels with the same axes, from -9 to 9 across and from 0 to 0.2 upwards. Each has the same dashed bell "
       "curve and a solid curve. Left, one sign: the solid curve has two humps at -2 and 2 and a valley between them, "
       "with two short bars at the bottom. Middle, four signs: the solid curve is close to the dashed one, with five short "
       "bars. Right, sixteen signs: the two curves cannot be told apart, with seventeen short bars.")


@figure("p5-gchn-constellation", size=(FULL, 1.6), panels=3, aspect="auto", alt=ALT)
def constellation(*panels):
    xs = [i / 20 for i in range(-180, 181)]
    for c, k in zip(panels, (1, 4, 16)):
        c.axes(-9, 9, 0, 8.2, xlabel="", ylabel="", xticks=[-6, -2, 2, 6], yticks=[4, 8], yticklabels=["0.1", "0.2"],
               origin=(-9, 0), over=0.8, zero="")
        c.curve([(x, 40 * output(k, x)) for x in xs], color="accent", width=1.1)
        c.curve([(x, 40 * phi(5, x)) for x in xs], color="ink", width=0.8, dash="dashed")
        for x, _ in levels(k):
            c.segment((x, 0), (x, 0.7), color="accent", width=1.4)
        c.caption = f"$k = {k}$"
