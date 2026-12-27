"""P7, Chapter 8, fig:mnlb-price. The least mean integrated squared error of the kernel estimate for n standard normal values,
against the error 1/n of the mean, on logarithmic axes. The program finds the best bandwidths and the errors of the table.
"""

import math

from mhb.figlib import WIDE, figure


def mise(n, h):
    s = 1 / (n * h) + (1 - 1 / n) / math.sqrt(1 + h * h) - 2 * math.sqrt(2) / math.sqrt(2 + h * h) + 1
    return s / (2 * math.sqrt(math.pi))


def best(n):
    """The bandwidth with the least error, by the golden section, and the error."""
    lo, hi, g = 0.01, 3.0, (math.sqrt(5) - 1) / 2
    for _ in range(80):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if mise(n, a) < mise(n, b) else (a, hi)
    return lo, mise(n, lo)


for n, h, e in ((100, 0.445, 0.00541), (1000, 0.272, 0.00103), (10000, 0.170, 0.000181)):
    assert abs(best(n)[0] - h) < 5e-4 and abs(best(n)[1] - e) < 5e-3 * e

XS = [1 + 0.1 * i for i in range(51)]
CURVE = [(x, math.log10(best(10 ** x)[1])) for x in XS]
START = CURVE[-1][1] + 0.8 * 5 + 0.35  # the line with the slope -4/5 lies 0.35 above the end of the curve
assert all(y < START - 0.8 * (x - 1) for x, y in CURVE)
assert abs((CURVE[-1][1] - CURVE[-11][1]) + 0.785) < 5e-4

ALT = ("Three falling lines on logarithmic axes, for n from 10 to a million. The dashed line of the mean falls fastest and "
       "ends at 0.000001. The solid curve of the kernel estimate starts lower, near 0.02, but falls more slowly. It crosses the dashed "
       "line near 1000 and is 5 times as high at the end. The dotted line lies above it and is nearly parallel to it on the right.")
assert abs(10 ** (CURVE[20][1] + 3) - 1.03) < 5e-3 and abs(10 ** (CURVE[50][1] + 6) - 5) < 0.05


@figure("p7-mnlb-price", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def price(c):
    c.axes(1, 6, -6, -1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-6, -5, -4, -3, -2, -1],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"],
           yticklabels=["10^{-6}", "10^{-5}", "10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}"], over=0.2, zero="", origin=(1, -6))
    c.segment((1, START), (6, START - 4), color="ink", width=1.1, dash="dotted")
    c.segment((1, -1), (6, -6), color="ink", width=0.9, dash="dashed")
    c.curve(CURVE)
