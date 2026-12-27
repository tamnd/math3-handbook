"""N24, Chapter 3, fig:hske-tikhonov. The error of Tikhonov's method for the derivative of a function with errors.

The equation is Vf = g with f = 1 - x^2, on 200 cells, with random errors up to .01. The three columns come from the
package examples/N24/schmidt (the data of its test TestDerivative): the error for alpha = 10^(i/16), i = -96, ..., 0,
and its part from the method and its part from the data for alpha = 10^(i/4), i = -24, ..., 0. The program computes the part of the method again, and it checks the
bound sqrt(alpha)/2 * 2/sqrt(3) of the proposition on the rates and the inequality of the triangle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ERROR = (1.7303, 1.6413, 1.5548, 1.4707, 1.3892, 1.3101, 1.2337, 1.1598, 1.0887, 1.0203, 0.95477, 0.89203, 0.83213,
         0.77509, 0.72089, 0.6695, 0.62087, 0.57495, 0.53167, 0.49096, 0.45274, 0.41692, 0.38343, 0.35218, 0.32308,
         0.29605, 0.27099, 0.2478, 0.2264, 0.20667, 0.18852, 0.17184, 0.15653, 0.1425, 0.12964, 0.11787, 0.10711,
         0.097265, 0.088275, 0.080069, 0.072587, 0.065773, 0.059576, 0.053949, 0.048847, 0.044231, 0.040062, 0.036305,
         0.032927, 0.029897, 0.02719, 0.024782, 0.022656, 0.020799, 0.019204, 0.017875, 0.016821, 0.016062, 0.015621,
         0.015528, 0.015808, 0.016482, 0.017563, 0.019061, 0.020987, 0.023355, 0.026187, 0.029514, 0.033377, 0.037827,
         0.042921, 0.048728, 0.055322, 0.062785, 0.071202, 0.08066, 0.091249, 0.10305, 0.11615, 0.13062, 0.14649,
         0.16381, 0.18258, 0.20276, 0.22429, 0.24707, 0.27095, 0.29575, 0.32126, 0.34723, 0.37339, 0.39949, 0.42525,
         0.45041, 0.47476, 0.49808, 0.52023)
METHOD = (2.0065e-6, 3.5608e-6, 6.3244e-6, 1.1236e-5, 1.9964e-5, 3.5467e-5, 6.2997e-5, 0.00011186, 0.00019853,
          0.00035212, 0.00062402, 0.0011046, 0.0019521, 0.0034424, 0.0060521, 0.010596, 0.018439, 0.031811, 0.054159,
          0.090318, 0.14573, 0.22367, 0.32078, 0.42489, 0.51999)
DATA = (1.7303, 1.3892, 1.0887, 0.83213, 0.62087, 0.45274, 0.32308, 0.2264, 0.15653, 0.1071, 0.072574, 0.048806,
        0.032785, 0.022159, 0.015081, 0.010256, 0.0069129, 0.0046144, 0.0030665, 0.0020396, 0.0013648, 0.00092405,
        0.00063011, 0.00042396, 0.00027564)
LOG = [i / 4 for i in range(-24, 1)]
FINE = [i / 16 for i in range(-96, 1)]
DELTA = 0.00554286
M = 200
_x = (np.arange(M) + 0.5) / M
_v = (np.where(_x[:, None] > _x[None, :], 1.0, 0.0) + np.eye(M) / 2) / M
_f = 1 - _x ** 2
for _l, _e, _m, _d in zip(LOG, ERROR[::4], METHOD, DATA):
    _a = 10 ** _l
    _h = np.linalg.solve(_a * np.eye(M) + _v.T @ _v, _v.T @ (_v @ _f))
    assert abs(math.sqrt(((_h - _f) ** 2).mean()) / _m - 1) < 1e-3
    assert _e <= (_m + _d) * 1.001 and _d <= DELTA / (2 * math.sqrt(_a)) and _m <= math.sqrt(_a / 3)
assert min(ERROR) == ERROR[59] and abs(10 ** FINE[59] / 0.0049 - 1) < 0.01

ALT = ("A curve with logarithmic scales, for alpha from 10 to the power -6 to 1. It falls from 1.7 to its lowest point "
       "0.016 near alpha = 0.005 and rises again to 0.5. A dashed line that falls the whole way joins it at the left, "
       "and a dashed line that rises the whole way joins it at the right. The dashed lines cross near the lowest point.")


@figure("n24-hske-tikhonov", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def tikhonov(c):
    c.axes(-6, 0, -4, 0.4, xlabel=r"\alpha", ylabel="", xticks=[-6, -4, -2, 0],
           xticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.25, zero="", origin=(-6, -4))
    e, m, d = [[(a, math.log10(v)) for a, v in zip(t, s)] for t, s in ((FINE, ERROR), (LOG, METHOD), (LOG, DATA))]
    c.curve([p for p in m if p[1] > -4], color="series2", width=1.0, dash="dashed")
    c.curve(d, color="series1", width=1.0, dash="dashed")
    c.curve(e, color="ink", width=1.4)
    c.text((-0.9, d[20][1]), "data", pos="below left", size="scriptsize", color="series1", gap=6)
    c.text(m[10], "method", pos="above left", size="scriptsize", color="series2", gap=4)
    c.text(e[20], "error", pos="above right", size="scriptsize", gap=3)
