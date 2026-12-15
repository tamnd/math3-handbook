"""S18, Chapter 4, fig:expf-slow (05-expf-vs-powers.md).

y = 1.1^x and y = x^2 for 0 <= x <= 110 (cut at 15000); they cross at about 1.051 and 95.7.
"""
import math

from mhb.figlib import FULL, figure

C1, C2 = 1.0513800, 95.7168302
assert abs(1.1 ** C1 - C1 ** 2) < 1e-6 and abs(1.1 ** C2 - C2 ** 2) / C2 ** 2 < 1e-6
assert 1.1 ** 110 > 110 ** 2
YM = 15000
XE = math.log(YM) / math.log(1.1)
assert 100 < XE < 101


@figure("s18-expf-slow", size=(FULL, 2.2), aspect="auto", alt="The curves y = 1.1 to the x and y = x squared for x from 0 to 110. For most of the picture the parabola is far above, while 1.1 to the x stays near the axis. Near x = 95.7 the curve 1.1 to the x crosses the parabola at a height of about 9200 and then climbs steeply above it.")
def slow(c):
    c.axes(0, 112, 0, 15500, xticks=[20, 40, 60, 80, 100], yticks=[5000, 10000])
    c.function(lambda x: x * x, 0, 110, n=301, color="ink")
    c.function(lambda x: 1.1 ** x, 0, XE, n=401, color="accent")
    c.segment((C2, 0), (C2, C2 ** 2), color="muted", dash="dotted")
    c.point((C2, C2 ** 2), color="ink", label=r"x \approx 95.7", pos="right")
    c.label((110, 12100), "x^2", pos="right", color="ink")
    c.label((XE, YM), "1.1^x", pos="left", color="accent")
