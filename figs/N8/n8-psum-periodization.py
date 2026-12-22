"""N8, Chapter 7, fig:psum-periodization. A Gaussian and its periodization, for two widths.

f(x) = e^{-pi x^2/sigma^2}/sigma has the integral 1. For sigma = 0.2 its periodization has separate bumps of height
5; for sigma = 1 it stays between 0.9136 and 1.0864. The program checks these numbers, and checks the periodization
against its Fourier series, whose coefficients are e^{-pi sigma^2 k^2}.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def f(s):
    return lambda x: math.exp(-PI * x * x / (s * s)) / s


def per(s):
    return lambda x: sum(f(s)(x + n) for n in range(-12, 13))


for s in (0.2, 1.0):
    for j in range(40):
        x = j / 40
        series = 1 + 2 * sum(math.exp(-PI * s * s * k * k) * math.cos(2 * PI * k * x) for k in range(1, 40))
        assert abs(per(s)(x) - series) < 1e-12
assert abs(per(0.2)(0) - 5) < 1e-12
assert round(per(1)(0.5), 4) == 0.9136 and round(per(1)(0), 4) == 1.0864

ALT = ("Two panels over the interval from -2.5 to 2.5. Left, for the width 0.2: the solid periodization is a row of "
       "separate narrow bumps of height 5 at the integers, and the dashed Gaussian is the same as the bump at 0. "
       "Right, for the width 1: the dashed Gaussian is a wide bump of height 1 at 0, and the solid periodization is "
       "a wave close to the constant 1.")


@figure("n8-psum-periodization", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def periodization(left, right):
    for c, s, top, ticks, cap in ((left, 0.2, 5.6, [1, 3, 5], r"$\sigma = 0.2$"),
                                  (right, 1.0, 1.25, [0.5, 1], r"$\sigma = 1$")):
        c.axes(-2.5, 2.5, 0, top, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=ticks, over=0.18, zero="0",
               origin=(-2.5, 0.0))
        c.function(per(s), -2.5, 2.5, n=500, color="series1", width=0.9)
        c.function(f(s), -2.5, 2.5, n=500, color="series2", width=0.9, dash="dashed")
        c.caption = cap
    right.label((1.5, per(1)(1.5)), r"f_{\mathrm{per}}", pos="above", size="scriptsize", color="series1", gap=5)
    right.label((0.55, f(1)(0.55)), "f", pos="right", size="scriptsize", color="series2", gap=3)
    left.label((1.08, per(0.2)(1.08)), r"f_{\mathrm{per}}", pos="right", size="scriptsize", color="series1", gap=3)
