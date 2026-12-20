"""P1, Chapter 6, fig:cl-normal-family. Normal densities for several means and variances.

Panel (a): N(mu, 1) for mu = -2, 0 and 2: the same bell moved along the line. Panel (b): N(0, sigma^2) for
sigma = 0.5, 1 and 2: the bell made narrow and tall or wide and flat, with the height 1 / (sigma sqrt(2 pi)) at the
centre. The program checks the heights at the centres and the inflection points mu +- sigma (where the second
derivative of the density changes sign).
"""

import math

from mhb.figlib import FULL, figure, style


def density(mu, s):
    return lambda x: math.exp(-(x - mu) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


for s in (0.5, 1.0, 2.0):
    f = density(0, s)
    assert abs(f(0) - 1 / (s * math.sqrt(2 * math.pi))) < 1e-15
    second = lambda x, f=f: (f(x + 1e-4) - 2 * f(x) + f(x - 1e-4)) / 1e-8
    assert second(s - 0.01) < 0 < second(s + 0.01)

ALT = ("Two panels. (a) Three equal bells centred at minus 2, 0 and 2. (b) Three bells centred at 0: a tall narrow "
       "one, a middle one and a low wide one.")


@figure("p1-normal-family", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def family(a, b):
    a.function(density(-2, 1), -5, 5, color="muted", width=style.VECTOR)
    a.function(density(0, 1), -5, 5, color="accent", width=style.CURVE)
    a.function(density(2, 1), -5, 5, color="accent", width=style.VECTOR, dash="dashed")
    for mu, lab in ((-2, r"\mu = -2"), (0, r"\mu = 0"), (2, r"\mu = 2")):
        a.label((mu, density(mu, 1)(mu)), lab, pos="above", size="scriptsize", halo=True)
    a.axes(-5, 5, 0, 0.5, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=(), zero="")
    a.caption = r"$\mathcal{N}(\mu, 1)$"
    b.function(density(0, 0.5), -5, 5, color="accent", width=style.CURVE)
    b.function(density(0, 1), -5, 5, color="accent", width=style.VECTOR, dash="dashed")
    b.function(density(0, 2), -5, 5, color="muted", width=style.VECTOR)
    b.label((0.45, density(0, 0.5)(0.45)), r"\sigma = \tfrac12", pos="right", size="scriptsize")
    b.label((1.2, density(0, 1)(1.2)), r"\sigma = 1", pos="above right", size="scriptsize")
    b.label((3.0, density(0, 2)(3.0)), r"\sigma = 2", pos="above right", size="scriptsize")
    b.axes(-5, 5, 0, 0.85, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=(), zero="")
    b.caption = r"$\mathcal{N}(0, \sigma^2)$"
