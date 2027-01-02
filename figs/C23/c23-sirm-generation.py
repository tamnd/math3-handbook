"""C23, Chapter 4, fig:sirm-generation. Two densities g of the generation interval with the mean 7 days
(ex:sirm-two-laws): the exponential law and the uniform law on [6, 8]. With r = 0.1 per day, eq:sirm-wallinga gives
R0 = 1.7 and R0 = 2.0104. The dashed curves are R0 e^(-r tau) g(tau), which are densities too.

The program checks both values of R0, the bound e^0.7 = 2.0138 of cor:sirm-growth-bounds, and that the dashed curves
have the integral 1.
"""

import math

from mhb.figlib import FULL, figure

R, T = 0.1, 7.0
R_EXP = 1 + R * T
R_UNI = math.exp(R * T) * R / math.sinh(R)
assert abs(R_EXP - 1.7) < 1e-12 and abs(R_UNI - 2.0104) < 5e-5 and R_UNI < math.exp(0.7) < 2.0139


def g_exp(x):
    return math.exp(-x / T) / T


H = 0.001
INT_EXP = sum(H * R_EXP * math.exp(-R * (k + 0.5) * H) * g_exp((k + 0.5) * H) for k in range(200000))
INT_UNI = sum(H * R_UNI * math.exp(-R * (6 + (k + 0.5) * H)) * 0.5 for k in range(2000))
assert abs(INT_EXP - 1) < 1e-6 and abs(INT_UNI - 1) < 1e-6
XS = [k * 0.1 for k in range(0, 301)]

ALT = ("Two panels with the time tau in days across, from 0 to 30 on the left and from 0 to 14 on the right. Left: the exponential density falls from 0.14 at "
       "tau = 0 towards 0; a dashed curve, the density weighted by R0 e^(-r tau), starts at 0.24 and falls faster. "
       "Right: the uniform density is a box of height 0.5 between 6 and 8 days; the dashed weighted density is a "
       "slightly sloped box of about the same height.")


@figure("c23-sirm-generation", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def generation(left, right):
    left.axes(0, 31, 0, 0.27, xlabel="\\tau", ylabel="", xticks=[7, 14, 21, 28], yticks=[0.1, 0.2], over=0.1)
    left.curve([(x, g_exp(x)) for x in XS], color="series1")
    left.curve([(x, R_EXP * math.exp(-R * x) * g_exp(x)) for x in XS], color="series2", dash="dashed")
    left.label((10, g_exp(10)), "g", pos="above right", size="footnotesize", color="series1")
    left.label((1.5, 0.21), "R_0 e^{-r\\tau} g", pos="right", size="footnotesize", color="series2")
    right.axes(0, 14.5, 0, 0.62, xlabel="\\tau", ylabel="", xticks=[2, 4, 6, 8, 10, 12, 14], yticks=[0.25, 0.5], over=0.1)
    right.polyline([(0, 0), (6, 0), (6, 0.5), (8, 0.5), (8, 0), (14, 0)], color="series1")
    y6, y8 = R_UNI * math.exp(-0.6) * 0.5, R_UNI * math.exp(-0.8) * 0.5
    right.curve([(6, 0), (6, y6)] + [(6 + k * 0.1, R_UNI * math.exp(-R * (6 + k * 0.1)) * 0.5) for k in range(21)]
                + [(8, 0)], color="series2", dash="dashed")
    right.label((8, 0.5), "g", pos="above right", size="footnotesize", color="series1")
    right.label((8, y8), "R_0 e^{-r\\tau} g", pos="right", size="footnotesize", color="series2")
