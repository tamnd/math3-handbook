"""S22, Chapter 6, fig:crr-strength (01-crr-association.md).

Four invented clouds of 30 points with r = -0.80, 0.00, 0.50 and 0.95 (computed below), drawn from normal numbers
with a fixed seed.
"""
import math
import random

from mhb.figlib import FULL, figure

from s22_crr_draw import corr, scatter

SETS = []
for target, seed in ((-0.8, 199), (0.0, 294), (0.5, 609), (0.95, 508)):
    random.seed(seed)
    xs = [random.gauss(0, 1) for _ in range(30)]
    e = [random.gauss(0, 1) for _ in range(30)]
    ys = [target * a + math.sqrt(1 - target ** 2) * b for a, b in zip(xs, e)]
    assert abs(corr(xs, ys) - target) < 5e-3
    SETS.append((xs, ys, target))


@figure("s22-crr-strength", size=(FULL, 1.5), panels=4, share=False, aspect="auto", alt="Four scatter plots of 30 points each. (a) r = -0.80: the points fall from left to right in a narrow band. (b) r = 0: a round cloud with no trend. (c) r = 0.50: the points rise in a wide band. (d) r = 0.95: the points rise in a narrow band close to a line.")
def strength(*panels):
    for c, (xs, ys, t) in zip(panels, SETS):
        c.axes(-3, 3, -3, 3, xlabel="", ylabel="", xticks=(), yticks=(), origin=(-3, -3), zero="", over=0.3)
        scatter(c, xs, ys, r=1.4)
        c.caption = "$r = %.2f$" % t if t else "$r = 0$"
