"""N4, Chapter 8, fig:strm-rayleigh. The Rayleigh quotient R[y] = int y'^2 / int w y^2 of the test functions
y_c(t) = t (1 - t) (1 + c t) for the string -y'' = lambda w y with w(t) = 1/(1+t)^2 and y(0) = y(1) = 0, against c
(thm:strm-rayleigh).

The program computes R by the trapezoidal rule on a fine grid, checks R(0) against the exact value 21.41 found in the
text, checks that every value lies above lambda_1 = 1/4 + (pi / ln 2)^2, and that the smallest value, near c = -0.35,
lies less than 1 percent above lambda_1.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

LAM1 = 0.25 + (math.pi / math.log(2.0)) ** 2
S = np.linspace(0.0, 1.0, 20001)


def rq(c):
    y = S * (1 - S) * (1 + c * S)
    yp = (1 - 2 * S) * (1 + c * S) + c * S * (1 - S)
    return float(np.trapezoid(yp ** 2, S) / np.trapezoid(y ** 2 / (1 + S) ** 2, S))


CS = np.linspace(-0.84, 0.66, 101)
RS = [rq(c) for c in CS]
assert min(RS) > LAM1
I = int(np.argmin(RS))
assert abs(CS[I] + 0.35) < 0.05 and RS[I] < 1.01 * LAM1
assert abs(rq(0.0) - 21.4126) < 1e-3

ALT = ("A curve of the Rayleigh quotient against the parameter c from about minus 0.85 to 0.65. It is shaped "
       "like a bowl with its lowest point near c = minus 0.35, at about 20.98. A dashed horizontal line at the "
       "first eigenvalue, about 20.79, lies below the whole curve.")
H_IN = 2.0


@figure("n4-strm-rayleigh", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def rayleigh(c):
    c.view(-1.25, 1.1, 20.25, 23.4)
    c.axes(-1.0, 0.95, 20.5, 23.2, xlabel="c", ylabel="R", xticks=[-0.5, 0, 0.5], yticks=[21, 22, 23],
           origin=(-1.0, 20.5), zero="", over=0.08)
    c.path([(-1.0, LAM1), (0.9, LAM1)], color="muted", width=style.CTRL, dash="dashed")
    c.label((0.9, LAM1), r"\lambda_1", pos="above left", color="muted", size="footnotesize")
    pts = [(float(x), r) for x, r in zip(CS, RS) if r < 23.2]
    c.path(pts, color="series1", width=style.CURVE)
    c.point((float(CS[I]), RS[I]), color="series1")
