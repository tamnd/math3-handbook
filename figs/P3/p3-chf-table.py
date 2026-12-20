"""P3, Chapter 6, fig:chf-table. Characteristic functions of six laws.

Panel (a) draws the real characteristic functions of three symmetric laws on [-8, 8]: the uniform law on [-1, 1]
with sin(t) / t, the standard normal law with exp(-t^2 / 2) and the standard Cauchy law with exp(-|t|). Panel (b)
draws the modulus |phi(t)| on [0, 13] for three laws that are not symmetric: Bernoulli(0.3), Poisson(2) and the
exponential law with the mean 1. The two lattice laws come back to the modulus 1 at t = 2 pi; the exponential law,
which has a density, does not. The program checks the values at 0 and at 2 pi.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def sinc(t):
    return 1.0 if t == 0 else math.sin(t) / t


def bern(t):
    return abs(0.7 + 0.3 * cmath.exp(1j * t))


def poisson(t):
    return abs(cmath.exp(2 * (cmath.exp(1j * t) - 1)))


def expo(t):
    return abs(1 / complex(1, -t))


TP = 2 * math.pi
assert abs(bern(0) - 1) < 1e-12 and abs(bern(TP) - 1) < 1e-12 and abs(poisson(TP) - 1) < 1e-12
assert expo(TP) < 0.16

ALT = ("Two panels. (a) Three even curves with the top 1 at t = 0: a wave sin(t)/t that takes negative values, a "
       "narrow bell, and a peak exp(-|t|) with heavier sides. (b) Three curves of modulus for t from 0 to 13: two "
       "of them fall and climb back to 1 at 2 pi and at 4 pi, and the third falls toward 0.")


@figure("p3-chf-table", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def table(a, b):
    a.axes(-8, 8, -0.45, 1.05, xlabel="t", ylabel="", xticks=[-6, -3, 0, 3, 6], yticks=[0, 0.5, 1],
           origin=(-8, -0.45), over=0.6)
    a.path([(-8, 0), (8, 0)], color="light", width=0.4)
    a.function(sinc, -8, 8, n=401, color="series1", width=0.8)
    a.function(lambda t: math.exp(-t * t / 2), -8, 8, n=401, color="series2", width=0.8)
    a.function(lambda t: math.exp(-abs(t)), -8, 8, n=401, color="series3", width=0.8)
    a.label((4.49, -0.22), r"\sin t / t", pos="below", size="footnotesize", color="series1")
    a.label((2.0, 0.6), r"e^{-t^2/2}", pos="right", size="footnotesize", color="series2")
    a.label((-2.6, 0.4), r"e^{-\lvert t \rvert}", pos="left", size="footnotesize", color="series3")
    a.caption = "symmetric laws"
    b.axes(0, 13, 0, 1.05, xlabel="t", ylabel="", xticks=[TP, 2 * TP], xticklabels=[r"2\pi", r"4\pi"],
           yticks=[0.5, 1], origin=(0, 0), over=0.6)
    b.function(bern, 0, 13, n=401, color="series1", width=0.8)
    b.function(poisson, 0, 13, n=401, color="series2", width=0.8)
    b.function(expo, 0, 13, n=401, color="series3", width=0.8)
    b.label((3.1, 0.92), r"\text{Bernoulli}", pos="above", size="footnotesize", color="series1")
    b.label((3.1, 0.02), r"\text{Poisson}", pos="above", size="footnotesize", color="series2",
            halo=True)
    b.label((9.5, 0.12), r"\text{exponential}", pos="above", size="footnotesize", color="series3",
            halo=True)
    b.caption = r"the modulus $\lvert \varphi(t) \rvert$"
