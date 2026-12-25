"""N7, Chapter 12, fig:lcvx-opening. A corner, its smoothed version, and the second derivatives.

Left: f(x) = |x|/2 and f_eps(x) = sqrt(x^2 + eps^2)/2 for eps = 0.3. Middle: the derivatives, the step sign(x)/2 and
the ramp x / (2 sqrt(x^2 + eps^2)). Right: f_eps''(x) = eps^2 / (2 (x^2 + eps^2)^(3/2)) for eps = 0.3 and 0.1, with
the peaks 1/(2 eps). The program checks the second derivative against finite differences, and checks that its integral
over [-L, L] tends to 1 as L grows.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f_eps(x, e):
    return 0.5 * np.sqrt(x * x + e * e)


def d1(x, e):
    return 0.5 * x / np.sqrt(x * x + e * e)


def d2(x, e):
    return 0.5 * e * e / (x * x + e * e) ** 1.5


_x = np.linspace(-2, 2, 401)
for _e in (0.3, 0.1):
    _h = 1e-4
    assert np.max(np.abs((d1(_x + _h, _e) - d1(_x - _h, _e)) / (2 * _h) - d2(_x, _e))) < 1e-4
    assert abs(d2(0.0, _e) - 1 / (2 * _e)) < 1e-12
    assert abs(d1(1e6, _e) - d1(-1e6, _e) - 1) < 1e-9
assert abs(d1(2, 0.3) - d1(-2, 0.3) - 0.98893) < 1e-4

ALT = ("Three panels. Left: the V-shaped graph of |x|/2 with a sharp corner at 0, and a smooth curve close to it "
       "that rounds the corner off a little above it. Middle: the derivatives. The derivative of |x|/2 is a step that "
       "jumps from -1/2 to 1/2 at 0; the smoothed one is an S-shaped ramp between the same levels. Right: the "
       "second derivatives of the smoothed functions for two values of epsilon, two bumps centred at 0; the bump "
       "for the smaller epsilon is narrower and about three times as tall.")


@figure("n7-lcvx-opening", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    a.axes(-2, 2, 0, 1.1, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[1], origin=(0, 0), over=0.2, zero="")
    a.function(lambda x: 0.5 * abs(x), -2, 2, color="series1")
    a.function(lambda x: float(f_eps(x, 0.3)), -2, 2, color="series2", dash="dashed")
    a.caption = r"$f$ and $f_\varepsilon$"
    b.axes(-2, 2, -0.6, 0.6, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-0.5, 0.5],
           yticklabels=[r"-\frac12", r"\frac12"], origin=(-2, 0), over=0.2, zero="")
    b.path([(-2, -0.5), (0, -0.5)], color="series1", width=1.2)
    b.path([(0, 0.5), (2, 0.5)], color="series1", width=1.2)
    b.function(lambda x: float(d1(x, 0.3)), -2, 2, color="series2", dash="dashed")
    b.caption = r"$f'$ and $f_\varepsilon'$"
    c.axes(-1, 1, 0, 5.4, xlabel="x", ylabel="", xticks=[0, 1], yticks=[1, 3, 5], origin=(-1, 0), over=0.15,
           zero="")
    c.function(lambda x: float(d2(x, 0.3)), -1, 1, n=300, color="series2", dash="dashed")
    c.function(lambda x: float(d2(x, 0.1)), -1, 1, n=400, color="series3")
    c.label((0.32, float(d2(0.32, 0.3))), r"\varepsilon = 0.3", pos="above right", size="scriptsize",
            color="series2", gap=2)
    c.label((0.1, float(d2(0.1, 0.1))), r"\varepsilon = 0.1", pos="right", size="scriptsize", color="series3",
            gap=3)
    c.caption = r"$f_\varepsilon''$"
