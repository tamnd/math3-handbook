"""N24, Chapter 6, fig:plem-cot. The kernel of the circle and the difference between an ellipse and the circle.

For gamma(s) = 2 cos s + i sin s the difference of the kernel gamma'(sigma)/(gamma(sigma) - gamma(s)) and
(1/2) cot((sigma - s)/2) is i/(3 e^{i(s + sigma)} - 1) + i/2, and the i/2 belongs to the circle. The program checks this.
"""

import cmath
import math

from mhb.figlib import FULL, figure

S = 1.0


def gamma(s):
    return complex(2 * math.cos(s), math.sin(s))


def speed(s):
    return complex(-2 * math.sin(s), math.cos(s))


def half_cot(u):
    return 0.5 / math.tan(u / 2)


def shape(u):
    return 1j / (3 * cmath.exp(1j * (2 * S + u)) - 1)


for _u in (-2.5, -0.7, 0.01, 1.3, 3.0):
    _k = speed(S + _u) / (gamma(S + _u) - gamma(S))
    assert abs(_k - half_cot(_u) - 0.5j - shape(_u)) < 1e-9 and abs(shape(_u)) <= 0.5

ALT = ("Two panels over u from minus pi to pi. Left, the graph of one half of the cotangent of u over 2. It falls from 0 to "
       "minus infinity at u = 0 and then from infinity to 0. Right, two smooth curves with values between minus one half "
       "and one half, without any singularity.")


@figure("n24-plem-cot", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def cot(left, right):
    ticks = dict(xticks=[-math.pi, math.pi], xticklabels=[r"-\pi", r"\pi"])
    left.axes(-math.pi, 3.7, -5, 5, xlabel="u", ylabel="", yticks=[4], over=0.4, zero="", **ticks)
    u0 = 2 * math.atan(0.1)
    left.function(half_cot, u0, math.pi, n=300, color="series1", width=1.3)
    left.function(half_cot, -math.pi, -u0, n=300, color="series1", width=1.3)
    right.axes(-math.pi, 3.7, -0.6, 0.6, xlabel="u", ylabel="", yticks=[-0.5, 0.5], yticklabels=["-0.5", "0.5"],
               over=0.05, zero="", **ticks)
    right.function(lambda u: shape(u).real, -math.pi, math.pi, n=300, color="series1", width=1.3)
    right.function(lambda u: shape(u).imag, -math.pi, math.pi, n=300, color="series2", width=1.3)
    right.label((-1.05, shape(-1.05).real), r"\operatorname{Re}", pos="above", size="footnotesize", color="series1", gap=4)
    right.label((1.1, shape(1.1).imag), r"\operatorname{Im}", pos="below", size="footnotesize", color="series2", gap=4)
