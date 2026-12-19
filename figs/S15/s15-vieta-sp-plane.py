"""S15, Chapter 11, fig:vieta-sp-plane (02-vieta-two-numbers.md).

The plane of sums S and products P. The parabola P = S^2/4; the region on and below it (shaded) holds the pairs
(S, P) of two real numbers. Points (10, 21) and (10, 25) are in it; (4, 8) is above the parabola.
"""
import numpy as np

from mhb.figlib import WIDE, figure

par = lambda s: s * s / 4
assert par(10) == 25 and par(4) < 8


@figure("s15-vieta-sp-plane", size=(WIDE, 2.6), aspect="auto", alt="Axes S and P with an upward parabola through the origin. The region below the parabola is shaded. A point at (10, 21) is inside the region, a point at (10, 25) is on the parabola, and a hollow point at (4, 8) is above it.")
def sp(c):
    n0 = len(c.items)
    c.axes(-8, 12, -8, 32, xlabel="S", ylabel="P", xticks=[-5, 4, 10], yticks=[8, 21, 25], grid=True)
    ss = np.linspace(-8, 11.3, 80)
    c.region([(s, par(s)) for s in ss] + [(11.3, -8), (-8, -8)], color="accent")
    # Put the tint under the grid and the axes, so that it does not hide the S axis:
    # give it the back layer of the axes and draw it first in that layer.
    tint = c.items.pop()
    tint["layer"] = c.items[n0]["layer"]
    c.items.insert(n0, tint)
    c.function(par, -8, 11.3, color="accent")
    c.point((10, 21), "(10, 21)", pos="right", color="ink")
    c.point((10, 25), "(10, 25)", pos="right", color="ink")
    c.point((4, 8), "(4, 8)", pos="above left", color="ink", hollow=True)
    c.label((-5, par(-5)), "P = \\tfrac{S^2}{4}", pos="above right", size="footnotesize", color="accent")
    c.text((2.5, -4.5), "two real numbers", pos="center", size="footnotesize")
