"""P5, Chapter 11, fig:ratd-grid. The loss of a grid with an ideal code for a normal variable with the variance 1.

For each width the program adds the exact chances and squared errors of the cells. The loss is the entropy of the cell
number minus half of log(1/D). It checks the table of the chapter and the limit 0.2546.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def loss(w):
    n = math.ceil(9 / w)
    entropy = error = 0.0
    for k in range(n):   # the cells on the right of 0, and by symmetry twice
        a, b, c = k * w, (k + 1) * w, (k + 0.5) * w
        p = 0.5 * (math.erfc(a / math.sqrt(2)) - math.erfc(b / math.sqrt(2)))
        fa, fb = (math.exp(-x * x / 2) / math.sqrt(2 * math.pi) for x in (a, b))
        if p > 0:
            entropy -= 2 * p * math.log2(p)
            error += 2 * (p + a * fa - b * fb - 2 * c * (fa - fb) + c * c * p)
    return entropy, error, entropy + 0.5 * math.log2(error)


LIMIT = 0.5 * math.log2(2 * math.pi * math.e / 12)
assert np.allclose(loss(1), [2.105, 0.08333, 0.312], atol=6e-4)
assert np.allclose(loss(0.5), [3.062, 0.02083, 0.269], atol=6e-4)
assert np.allclose(loss(0.25), [4.051, 0.00521, 0.258], atol=6e-4)
assert abs(LIMIT - 0.2546) < 5e-5 and abs(loss(0.05)[2] - LIMIT) < 5e-4
POINTS = [(w, loss(w)[2]) for w in np.linspace(0.05, 2, 118)]
assert all(b[1] > a[1] > LIMIT for a, b in zip(POINTS, POINTS[1:]))

ALT = ("A rising curve over the width of the cells from 0 to 2. It starts near the height 0.255, is at 0.258 for the width "
       "0.25, at 0.269 for 0.5 and at 0.312 for 1, and ends at 0.48 for the width 2. A dashed horizontal line marks "
       "the height 0.2546.")


@figure("p5-ratd-grid", size=(0.9 * FULL, 2.3), aspect="auto", alt=ALT)
def grid(c):
    c.axes(0, 2, 0, 0.55, xlabel="\\Delta", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.1, 0.2546, 0.4, 0.5],
           origin=(0, 0), over=0.06, zero="")
    c.segment((0, LIMIT), (2, LIMIT), color="ink", width=0.8, dash="dashed")
    c.curve(POINTS)
    for w in (0.25, 0.5, 1):
        c.point((w, loss(w)[2]), color="accent", r=2)
