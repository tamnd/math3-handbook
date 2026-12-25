"""N13, Chapter 4, fig:hcz-truncations. Truncations with no limit.

For n = 1, s = 1 and f = 1_[-1,1] the value T_eps f(0) is 2(1 - eps^i)/i. With t = log(1/eps) it is 2 sin t - 2i(1 - cos t), a
point of the circle with the center -2i and the radius 2.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def value(t):
    return 2 * (1 - cmath.exp(-1j * t)) / 1j


def integral(t, n=20000):
    """2 int_eps^1 y^(-1 + i) dy with y = e^(-v), by midpoints."""
    return 2 * sum(cmath.exp(-1j * t * (k + 0.5) / n) for k in range(n)) * t / n


END = 13.5
for t in (0.7, 2.0, 5.0):
    assert abs(value(t) - integral(t)) < 1e-6 and abs(abs(value(t) + 2j) - 2) < 1e-12
    assert abs(value(t + 2 * math.pi) - value(t)) < 1e-12
    assert abs(value(t) - complex(2 * math.sin(t), -2 * (1 - math.cos(t)))) < 1e-12
FOUR = [(0, "0", "above right"), (math.pi / 2, r"\tfrac\pi2", "right"), (math.pi, r"\pi", "below right"),
        (3 * math.pi / 2, r"\tfrac{3\pi}2", "left")]

ALT = ("Two panels. Left: two waves with the period 2 pi. The solid one goes between -2 and 2, and the dashed one between -4 "
       "and 0. Right: a circle in the complex plane that touches the real axis at 0, with four marked points.")


@figure("n13-hcz-truncations", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def truncations(left, right):
    left.axes(0, END, -4.4, 2.5, xlabel="", ylabel="", xticks=(), yticks=[-4, -2, 2], over=0.4)
    for k, tex in enumerate((r"\pi", r"2\pi", r"3\pi", r"4\pi"), 1):
        left.segment((k * math.pi, -0.09), (k * math.pi, 0.09), color="ink", width=0.6)
        left.label((k * math.pi, 0), tex, pos="above right" if k % 2 else "above left", size="footnotesize", gap=2.5)
    left.function(lambda t: value(t).real, 0, END, color="series1", width=1.2)
    left.function(lambda t: value(t).imag, 0, END, color="series2", width=1.2, dash="dashed")
    left.caption = r"$T_\varepsilon f(0)$ against $\log\frac1\varepsilon$"
    right.axes(-2.9, 2.9, -4.4, 1, xlabel="", ylabel="", xticks=[-2, 2], yticks=[-4, -2], over=0.3, zero="",
               bare=("y-4",))
    right.label((0, -4), "-4", pos="below left", size="footnotesize", gap=3)
    right.curve([(value(t).real, value(t).imag) for t in [2 * math.pi * k / 120 for k in range(121)]], color="series4",
                width=1.2)
    for t, tex, pos in FOUR:
        right.point((value(t).real, value(t).imag), color="ink", r=1.8)
        right.label((value(t).real, value(t).imag), tex, pos=pos, size="scriptsize", gap=3)
    right.caption = "the same values in the plane"
