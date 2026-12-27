"""N23, Chapter 2, fig:eums-trapezoid. The error of the trapezoidal rule with n intervals on [0, 1].

The functions are 1/(2 + cos 2 pi x), whose integral is 1/sqrt(3), and e^x, whose integral is e - 1. The error for the
first one is 2 r^n / (sqrt(3) (1 - r^n)) times a sign, with r = 2 - sqrt(3): this comes from the poles of the function.
The program compares this with the rule in double precision for small n, and uses the formula for all n, because at
n = 24 the error is only 2.2e-14.
"""

import math

from mhb.figlib import FULL, figure

R = 2 - math.sqrt(3)


def rule(f, n):
    return (math.fsum(f(k / n) for k in range(1, n)) + (f(0) + f(1)) / 2) / n


def cosine(n):
    """The absolute error for 1/(2 + cos 2 pi x), from the Fourier series with the ratio -r."""
    q = (-R) ** n
    return abs(2 * q / (1 - q)) / math.sqrt(3)


def exponential(n):
    return rule(math.exp, n) - (math.e - 1)


for _n in range(2, 15):
    _e = abs(rule(lambda x: 1 / (2 + math.cos(2 * math.pi * x)), _n) - 1 / math.sqrt(3))
    assert abs(_e / cosine(_n) - 1) < 1e-6
assert abs(cosine(2) / 0.0893164 - 1) < 1e-5 and abs(cosine(24) / 2.166e-14 - 1) < 1e-3
assert abs(exponential(24) / 2.48587e-4 - 1) < 1e-4 and abs(exponential(2) / 0.0356493 - 1) < 1e-5

ALT = ("The logarithm of the error against the number n of intervals from 2 to 24. The dots for the periodic function "
       "lie close to a straight line that falls from about -1 to about -13.7. The circles for the exponential function "
       "fall slowly from about -1.4 to -3.6.")


@figure("n23-eums-trapezoid", size=(FULL * 0.76, 2.4), aspect="auto", alt=ALT)
def trapezoid(c):
    c.axes(0, 25.5, -15, 0.6, xlabel="n", ylabel=r"\log_{10}", xticks=[4, 8, 12, 16, 20, 24],
           yticks=[-14, -12, -10, -8, -6, -4, -2, 0], over=0.8, zero="", origin=(0, -15))
    for e, col, hollow, name, pos in ((cosine, "series1", False, r"1/(2 + \cos 2\pi x)", "below left"),
                                      (exponential, "series2", True, "e^x", "above")):
        pts = [(n, math.log10(e(n))) for n in range(2, 25)]
        c.points(pts, color=col, hollow=hollow, r=1.5)
        c.label(pts[12], name, pos=pos, size="scriptsize", color=col, gap=5)
