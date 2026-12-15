"""P1, Chapter 6, fig:cl-gamma. Gamma densities.

Panel (a): Gamma(alpha, 1) for alpha = 0.5, 1, 2 and 5, with the density x^{alpha-1} e^{-x} / Gamma(alpha). For alpha < 1
it is unbounded at 0, for alpha = 1 it is the exponential density, and for alpha > 1 it has its peak at alpha - 1.
Panel (b): Gamma(alpha, alpha) for alpha = 1, 4 and 16, all with the mean 1 and the variance 1 / alpha; the density
gets narrower and more symmetric. The program checks the peaks and the means by Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def gamma_pdf(a, lam):
    return lambda x: lam ** a * x ** (a - 1) * math.exp(-lam * x) / math.gamma(a) if x > 0 else 0.0


def simpson(f, a, b, n=20000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, n)))


for a in (2, 5):
    xs = np.linspace(0.01, 12, 12000)
    assert abs(xs[np.argmax([gamma_pdf(a, 1)(x) for x in xs])] - (a - 1)) < 2e-3
for a in (4, 16):
    f = gamma_pdf(a, a)
    assert abs(simpson(f, 0, 12) - 1) < 1e-9 and abs(simpson(lambda x: x * f(x), 0, 12) - 1) < 1e-9

ALT = ("Two panels. (a) Four curves on 0 to 10: one that falls from infinity at 0, the exponential curve that starts "
       "at 1, a hump with its peak at 1 and a lower, wider hump with its peak at 4. (b) Three curves with the mean 1: "
       "the exponential curve, a hump, and a tall narrow bell around 1.")


@figure("p1-gamma-family", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def gamma_family(p, q):
    p.function(gamma_pdf(0.5, 1), 0.02, 10, n=400, ymax=1.2, color="muted", width=style.VECTOR, dash="dashed")
    p.function(gamma_pdf(1, 1), 0, 10, color="muted", width=style.VECTOR)
    p.function(gamma_pdf(2, 1), 0, 10, color="accent", width=style.VECTOR, dash="dashed")
    p.function(gamma_pdf(5, 1), 0, 10, color="accent", width=style.CURVE)
    p.label((0.22, gamma_pdf(0.5, 1)(0.22)), r"\alpha = \tfrac12", pos="right", size="scriptsize")
    p.label((0.7, gamma_pdf(1, 1)(0.7)), r"\alpha = 1", pos="above right", size="scriptsize")
    p.label((1.5, gamma_pdf(2, 1)(1.5)), r"\alpha = 2", pos="above right", size="scriptsize")
    p.label((4, gamma_pdf(5, 1)(4)), r"\alpha = 5", pos="above", size="scriptsize")
    p.axes(0, 10, 0, 1.2, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.5, 1], zero="0")
    p.caption = r"$\operatorname{Gamma}(\alpha, 1)$"
    q.function(gamma_pdf(1, 1), 0, 3, color="muted", width=style.VECTOR)
    q.function(gamma_pdf(4, 4), 0, 3, color="accent", width=style.VECTOR, dash="dashed")
    q.function(gamma_pdf(16, 16), 0, 3, n=400, color="accent", width=style.CURVE)
    q.label((2.4, gamma_pdf(1, 1)(2.4)), r"\alpha = 1", pos="above right", size="scriptsize")
    q.label((1.6, gamma_pdf(4, 4)(1.6)), r"\alpha = 4", pos="above right", size="scriptsize")
    q.label((1.18, gamma_pdf(16, 16)(1.18)), r"\alpha = 16", pos="right", size="scriptsize")
    q.axes(0, 3, 0, 1.7, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5], zero="0")
    q.caption = r"$\operatorname{Gamma}(\alpha, \alpha)$, the mean 1"
