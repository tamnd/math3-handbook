"""N12, Chapter 5, fig:ston-dilation. The dilation group (U(theta) f)(x) = exp(theta/2) f(exp(theta) x) on L^2(R).

f(x) = (1 - x^2)^2 on [-1, 1]. (a) U(theta) f for theta = -0.5, 0, 0.5, supported in [-exp(-theta), exp(-theta)]
with peak exp(theta/2). (b) The densities |U(theta) f|^2, with peaks exp(theta), whose areas all equal
||f||^2 = 256/315. The program checks the areas by the trapezoid rule.
"""

import numpy as np

from mhb.figlib import FULL, figure

THETAS = (-0.5, 0.0, 0.5)


def bump(x):
    x = np.asarray(x, dtype=float)
    return np.where(np.abs(x) < 1, (1 - x * x) ** 2, 0.0)


def dilated(theta, x):
    return np.exp(theta / 2) * bump(np.exp(theta) * x)


X = np.linspace(-2, 2, 400001)
for th in THETAS:
    assert abs(np.trapezoid(dilated(th, X) ** 2, X) - 256 / 315) < 1e-9
    assert abs(dilated(th, 0.0) - np.exp(th / 2)) < 1e-15

ALT = ("Two panels. Left: three bumps centred at 0: a low wide one reaching about 1.65 on each side with height 0.78, "
       "the bump of height 1 on [-1, 1], and a tall narrow one of height 1.28 on about [-0.61, 0.61]. Right: their "
       "squares, with heights 0.61, 1 and 1.65, which enclose the same area.")


@figure("n12-ston-dilation", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def dilation(a, b):
    a.axes(-2, 2, 0, 1.8, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[0.5, 1, 1.5], origin=(-2, 0), zero="")
    b.axes(-2, 2, 0, 1.8, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[0.5, 1, 1.5], origin=(-2, 0), zero="")
    for th, col in zip(THETAS, ("series1", "series2", "series3")):
        a.function(lambda x, th=th: float(dilated(th, x)), -2, 2, n=400, color=col)
        b.function(lambda x, th=th: float(dilated(th, x) ** 2), -2, 2, n=400, color=col)
    a.label((1.2, float(dilated(-0.5, 1.2))), r"\theta = -0.5", pos="above right", size="scriptsize",
            color="series1")
    a.label((0, 1.28), "0.5", pos="right", size="scriptsize", color="series3")
    b.label((0, float(np.exp(0.5))), r"\theta = 0.5", pos="right", size="scriptsize", color="series3")
    a.caption = r"$U(\theta) f$"
    b.caption = r"$|U(\theta) f|^2$"
