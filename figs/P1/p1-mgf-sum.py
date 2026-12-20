"""P1, Chapter 9, fig:gf-mgf-sum. The sum of two independent Exp(1) variables.

Panel (a): the densities e^{-x} of Exp(1) and x e^{-x} of Gamma(2, 1). The program checks that the convolution of
e^{-x} with itself, computed numerically, is x e^{-x} at x = 1, 2, 4. Panel (b): the mgfs 1/(1 - t) and 1/(1 - t)^2
on (-1, 0.6); the second is the square of the first.
"""

import math

from mhb.figlib import FULL, figure, style


def f1(x):
    return math.exp(-x)


def f2(x):
    return x * math.exp(-x)


for x in (1.0, 2.0, 4.0):
    n = 4000
    dy = x / n
    conv = sum(f1((k + 0.5) * dy) * f1(x - (k + 0.5) * dy) * dy for k in range(n))
    assert abs(conv - f2(x)) < 1e-6


def m1(t):
    return 1 / (1 - t)


def m2(t):
    return 1 / (1 - t) ** 2


assert all(abs(m2(t) - m1(t) ** 2) < 1e-12 for t in (-0.9, -0.3, 0.2, 0.55))

ALT = ("Two panels. (a) A density that falls from 1 at the origin, and a density that starts at 0, rises to a "
       "peak at 1 and falls. (b) Two increasing curves through (0, 1); the lower one is the mgf of one exponential "
       "variable and the upper one, its square, is the mgf of the sum.")


@figure("p1-mgf-sum", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def mgf_sum(a, b):
    a.axes(0, 6.3, 0, 1.08, xlabel="x", ylabel="", xticks=[1, 3, 5], yticks=[0.5, 1], origin=(0, 0))
    a.function(f1, 0, 6, color="ink", width=style.VECTOR)
    a.function(f2, 0, 6, color="accent", width=style.CURVE)
    a.label((0.6, f1(0.6)), r"e^{-x}", pos="above right", size="scriptsize")
    a.label((2.2, f2(2.2)), r"x e^{-x}", pos="above right", size="scriptsize", color="accent")
    a.caption = r"densities of $X_1$ and $X_1 + X_2$"
    b.axes(-1.05, 0.7, 0, 6.6, xlabel="t", ylabel="", xticks=[-0.5, 0.5], yticks=[2, 4, 6], origin=(0, 0))
    b.function(m1, -1, 0.6, color="ink", width=style.VECTOR)
    b.function(m2, -1, 0.6, color="accent", width=style.CURVE)
    b.label((0.6, m1(0.6)), r"1/(1 - t)", pos="right", size="scriptsize")
    b.label((0.5, m2(0.5)), r"1/(1 - t)^2", pos="left", size="scriptsize", color="accent")
    b.point((0, 1), r=1.4)
    b.caption = "their mgfs"
