"""N5, Chapter 11, fig:ent-jensen.

Panel (a): the zeros 1/2 and -0.3i of p(z) = (z - 1/2)(z + 0.3i)(z - 2) inside the unit circle and the zero 2 outside.
Panel (b): log|p(e^{it})| for 0 <= t <= 2 pi and its mean log 2 = 0.693 (dashed). The left side of Jensen's formula is
log 0.3 + log 2 + log(10/3) = log 2.

The method: the program computes the mean by the trapezoid rule with 4000 points and checks both sides.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZEROS = (0.5, -0.3j, 2.0)


def p(z):
    return (z - ZEROS[0]) * (z - ZEROS[1]) * (z - ZEROS[2])


def g(t):
    return math.log(abs(p(cmath.exp(1j * t))))


N = 4000
MEAN = sum(g(2 * math.pi * k / N) for k in range(N)) / N
LEFT = math.log(abs(p(0))) + sum(math.log(1 / abs(a)) for a in ZEROS if abs(a) < 1)
assert abs(LEFT - math.log(2)) < 1e-12
assert abs(MEAN - math.log(2)) < 1e-9
assert round(math.log(2), 3) == 0.693
HI = max(g(2 * math.pi * k / N) for k in range(N))
LO = min(g(2 * math.pi * k / N) for k in range(N))
assert HI < 2.0 and LO > -1.0
ALT = ("Two panels. On the left, the unit circle with two dots inside, at 1/2 and -0.3i, and one dot outside at 2. "
       "On the right, a graph over t from 0 to 2 pi of a curve that starts near -0.7, rises to about 1.6 near t = "
       "pi and falls back, with a dashed horizontal line at log 2.")


@figure("n5-ent-jensen", size=(FULL, 1.75), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def jensen(a, b):
    a.view(-1.35, 2.4, -1.3, 1.35)
    a.axes(-1.25, 2.25, -1.2, 1.2, xlabel="x", ylabel="y", xticks=[], yticks=[], zero="", over=0.1)
    a.circle((0, 0), 1, color="ink", width=0.9)
    for z in ZEROS:
        a.point((z.real, z.imag), color="ink", r=1.8)
    a.label((0.5, 0), "1/2", pos="above", size="scriptsize")
    a.label((0, -0.3), "-0.3i", pos="right", size="scriptsize")
    a.label((2.0, 0), "2", pos="above", size="scriptsize")
    a.caption = "Two zeros inside $|z| = 1$"
    b.view(-0.5, 7.0, LO - 0.4, HI + 0.4)
    b.axes(0, 6.6, LO - 0.2, HI + 0.15, xlabel="t", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-0.5, 0.5, 1, 1.5], over=0.2)
    b.function(g, 0, 2 * math.pi, n=600, color="series1", width=1.0)
    b.segment((0, math.log(2)), (2 * math.pi, math.log(2)), color="ink", width=0.7, dash="dashed")
    b.label((2 * math.pi, math.log(2)), r"\log 2", pos="right", size="scriptsize")
    b.caption = r"$\log |p(e^{it})|$ and its mean"
