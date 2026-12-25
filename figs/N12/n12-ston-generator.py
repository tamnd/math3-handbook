"""N12, Chapter 5, fig:ston-generator. Difference quotients of the translation group (T(t) u)(x) = u(x + t).

(a) The quotients (T(t) u - u)/t for u = exp(-pi x^2) at t = 0.5, 0.2 and 0.05, and u' = -2 pi x exp(-pi x^2)
dashed. (b) The norms ||(T(t) u - u)/t|| against t in [0.06, 1]: for the Gaussian they equal
(sqrt 2 (1 - exp(-pi t^2 / 2)))^{1/2} / t, which tends to ||u'|| = (pi / sqrt 2)^{1/2}, about 1.49 (dashed); for the
indicator of [0, 1] they equal (2/t)^{1/2}. The program computes the norms by the trapezoid rule on a grid and checks
both closed forms.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(-8, 9, 170001)
DX = X[1] - X[0]


def gauss(x):
    return np.exp(-np.pi * x * x)


def indicator(x):
    return ((x >= 0) & (x < 1)).astype(float)


def gauss_norm(t):
    return float(np.sqrt(np.sqrt(2) * (1 - np.exp(-np.pi * t * t / 2))) / t)


UPRIME = float(np.sqrt(np.pi / np.sqrt(2)))
assert abs(UPRIME - 1.4904) < 1e-4
assert abs(np.sqrt(np.trapezoid((2 * np.pi * X * gauss(X)) ** 2, X)) - UPRIME) < 1e-9
for t in (0.06, 0.1, 0.25, 0.5, 1.0):
    q = (gauss(X + t) - gauss(X)) / t
    assert abs(np.sqrt(np.trapezoid(q * q, X)) - gauss_norm(t)) < 1e-8
    k = round(t / DX)
    r = (indicator(X + k * DX) - indicator(X)) / (k * DX)
    assert abs(np.sqrt(np.sum(r * r) * DX) / np.sqrt(2 / (k * DX)) - 1) < 1e-3
assert gauss_norm(0.06) < UPRIME and UPRIME - gauss_norm(0.06) < 0.01
TS = np.linspace(0.06, 1, 189)

ALT = ("Two panels. Left: three curves of difference quotients of the Gaussian, odd-looking waves with a trough near "
       "x = 0.4 and a crest near x = -0.4, approaching the dashed derivative curve as t goes from 0.5 to 0.05. Right: "
       "against t from 0 to 1, the norm for the Gaussian rises slowly from about 1.06 at t = 1 to the dashed level "
       "1.49 as t decreases, while the norm for the indicator rises from about 1.4 at t = 1 to almost 6 at t = 0.06.")


@figure("n12-ston-generator", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def generator(a, b):
    a.axes(-2, 2, -1.7, 1.7, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-1, 1], origin=(-2, 0), zero="",
           bare="x1")
    a.label((1, 0), "1", pos="above", size="footnotesize", gap=2.6)
    for t, col in ((0.5, "series1"), (0.2, "series2"), (0.05, "series3")):
        a.function(lambda x, t=t: float((gauss(x + t) - gauss(x)) / t), -2, 2, n=240, color=col)
    a.function(lambda x: float(-2 * np.pi * x * gauss(x)), -2, 2, n=240, color="ink", width=0.7, dash="dashed")
    a.label((-0.9, float((gauss(-0.4) - gauss(-0.9)) / 0.5)), "t = 0.5", pos="left", size="scriptsize",
            color="series1")
    a.label((0.4, -1.52), "u'", pos="below right", size="scriptsize")
    b.axes(0, 1, 0, 6.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[2, 4, 6], over=0.08)
    b.curve([(float(t), gauss_norm(t)) for t in TS], color="series1")
    b.curve([(float(t), float(np.sqrt(2 / t))) for t in TS], color="series2")
    b.curve([(0, UPRIME), (1, UPRIME)], color="ink", width=0.7, dash="dashed")
    b.label((1, gauss_norm(1)), "Gaussian", pos="below left", size="scriptsize", color="series1", math=False)
    b.label((0.2, float(np.sqrt(2 / 0.2))), r"\chi_{[0, 1]}", pos="above right", size="scriptsize",
            color="series2")
    a.caption = r"$(T(t) u - u)/t$ and $u'$"
    b.caption = r"$\lVert (T(t) u - u)/t \rVert$"
