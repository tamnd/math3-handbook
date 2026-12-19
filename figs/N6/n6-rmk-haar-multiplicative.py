"""N6, Chapter 12, fig:rmk-haar-multiplicative. The intervals [a, 2a] have the same measure dx/x.

The figure draws the graph of 1/x on [0.2, 4.4] and shades the region under it over [a, 2a] for a = 1/4, 1/2, 1 and
2, in two alternating tints. Each region has area int_a^{2a} dx/x = log 2, about 0.693. The intervals are the images
of [1/4, 1/2] under the maps x -> c x with c = 1, 2, 4 and 8, so the measure dx/x is invariant under multiplication.

The program checks each area by the midpoint rule with 20000 cells (to 1e-8).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AS = [0.25, 0.5, 1.0, 2.0]
for a0 in AS:
    xm = a0 + (np.arange(20000) + 0.5) * a0 / 20000
    assert abs((1 / xm).sum() * a0 / 20000 - math.log(2)) < 1e-8

ALT = ("The graph of 1 over x for x from 0.2 to 4.4. The regions under it over the intervals from a to 2a, for a "
       "equal to one quarter, one half, 1 and 2, are shaded. They are tall and thin on the left and low and wide on "
       "the right, and all have the same area.")


@figure("n6-rmk-haar-multiplicative", size=(FULL, 1.9), aspect="auto", alt=ALT)
def mult(a):
    a.axes(0, 4.4, 0, 4.4, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1, 2, 4],
           xticklabels=[r"\tfrac14", r"\tfrac12", "1", "2", "4"], yticks=[1, 2, 3, 4], over=0.15)
    for i, a0 in enumerate(AS):
        xs = np.linspace(a0, 2 * a0, 80)
        pts = [(a0, 0)] + [(x, 1 / x) for x in xs] + [(2 * a0, 0)]
        a.region(pts, color="accent", k=0.55 if i % 2 == 0 else 0.8)
    xs = np.linspace(0.227, 4.4, 600)
    a.path([(x, 1 / x) for x in xs], color="ink", width=1.0)
    a.label((3.3, 1 / 3.3), r"y = 1/x", pos="above right", size="footnotesize")
