"""S18, Chapter 8, fig:logl-power (02-logl-quotient-power.md).

y = log_2(x^2) = 2 log_2 x for 0 < x <= 8 (solid), and y = log_2 x (dashed). At x = 4 the heights are 2 and 4.
"""
import math

from mhb.figlib import FULL, figure

L2 = lambda x: math.log2(x)
assert L2(4) == 2 and L2(4 ** 2) == 4 == 2 * L2(4)
assert abs(L2(0.125 ** 2) - (-6)) < 1e-12


@figure("s18-logl-power", size=(FULL * 0.85, 1.9), aspect="auto", alt="Two increasing curves through (1, 0): a solid curve y = log base 2 of x squared, which equals 2 log base 2 of x, and a dashed curve y = log base 2 of x. At x = 4 the dashed curve has the height 2 and the solid curve the height 4.")
def fig(c):
    c.axes(0, 8.2, -4, 6.2, xlabel="x", ylabel="y", xticks=[1, 2, 4, 6, 8], yticks=[-4, -2, 2, 4, 6])
    c.function(lambda x: 2 * L2(x), 0.25, 8, color="series1")
    c.function(L2, 0.0625, 8, color="series2", dash="dashed")
    c.segment((4, 0), (4, 4), color="muted", dash="dotted")
    c.point((4, 2), color="series2")
    c.point((4, 4), color="series1")
    c.label((1.2, 5.6), r"y = \log_2(x^2) = 2\log_2 x", pos="right", color="series1", size="footnotesize")
    c.label((8, 3), r"y = \log_2 x", pos="below left", color="series2", size="footnotesize")
