"""S18, Chapter 9, fig:xeq-two-bases (02-xeq-take-logs.md).

y = 2^x and y = 3^(x-1) cross once, at x = log 3 / log 1.5 ~ 2.710, height ~ 6.54.
"""
import math

from mhb.figlib import FULL, figure

XC = math.log(3) / math.log(1.5)
assert abs(XC - 2.7095) < 1e-4 and abs(2 ** XC - 3 ** (XC - 1)) < 1e-9 and abs(2 ** XC - 6.54) < 0.005
YM = 14


@figure("s18-xeq-two-bases", size=(FULL * 0.65, 2.3), aspect="auto", alt="Two rising curves, y = 2 to the x and y = 3 to the x minus 1. On the left 2 to the x is higher. They cross once, at x about 2.710 and height about 6.54; to the right, 3 to the x minus 1 is higher and steeper.")
def two_bases(c):
    c.axes(-1.5, 3.9, 0, YM, xticks=[1, 2, 3], yticks=[4, 8, 12])
    c.function(lambda x: 2 ** x, -1.5, math.log2(YM), n=201, color="series1")
    c.function(lambda x: 3 ** (x - 1), -1.5, 1 + math.log(YM, 3), n=201, color="series2")
    c.point((XC, 2 ** XC), color="ink", label=r"(2.710,\ 6.54)", pos="left")
    c.segment((XC, 0), (XC, 2 ** XC), color="light", dash="dotted")
    c.label((3.3, 2 ** 3.3), "2^x", pos="right", color="series1")
    c.label((3.1, 3 ** 2.1), "3^{x-1}", pos="left", color="series2")
