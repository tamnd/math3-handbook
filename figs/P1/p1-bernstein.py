"""P1, Chapter 10, fig:lln-bernstein. Bernstein polynomials of sin(2 pi x), and the binomial weights behind them.

Panel (a): f(x) = sin(2 pi x) and B_n f(x) = E[f(S_n / n)] for S_n binomial(n, x), n = 5, 20, 100, computed with
log-gamma weights on a grid of 801 points. Panel (b): the weights P(S_n = k) at x = 0.3 against k / n, for n = 20
(bars) and n = 100 (dots). The program checks the largest errors 0.541, 0.177 and 0.0385 of the caption, that they
lie in [0.27, 0.3] (and the mirror points), the value B_100 f(1/4) = 0.9637, and the weights outside [0.2, 0.4]:
0.220 for n = 20 and 0.0214 for n = 100.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def weights(n, x):
    k = np.arange(n + 1)
    if x <= 0 or x >= 1:
        return (k == round(n * x)).astype(float)
    lg = np.array([math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) for j in k])
    return np.exp(lg + k * math.log(x) + (n - k) * math.log(1 - x))


def f(x):
    return np.sin(2 * np.pi * x)


def bern(n, x):
    return float(weights(n, x) @ f(np.arange(n + 1) / n))


XS = np.linspace(0, 1, 801)
B = {n: np.array([bern(n, x) for x in XS]) for n in (5, 20, 100)}
for n, want in ((5, 0.541), (20, 0.177), (100, 0.0385)):
    err = np.abs(B[n] - f(XS))
    assert abs(err.max() - want) < 1e-3
    left = XS[np.argmax(np.where(XS < 0.5, err, 0))]
    assert 0.27 <= left <= 0.3
assert abs(bern(100, 0.25) - 0.9637) < 1e-4
W = {n: weights(n, 0.3) for n in (20, 100)}
FAR = {n: W[n][(10 * np.arange(n + 1) < 2 * n) | (10 * np.arange(n + 1) > 4 * n)].sum() for n in W}
assert abs(FAR[20] - 0.2204) < 1e-4 and abs(FAR[100] - 0.0214) < 1e-4

ALT = ("Two panels. (a) One period of a sine curve in grey, from 0 up to 1, down to minus 1 and back to 0, with "
       "three smooth curves that have the same shape but smaller peaks; the one for n = 100 is close to the sine "
       "curve. (b) Two bell shaped sets of weights centred at 0.3: wide bars for n = 20 and a narrower row of dots "
       "for n = 100.")


@figure("p1-bernstein", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def bernstein(a, b):
    a.axes(0, 1, -1.1, 1.1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], origin=(0, 0), over=0.12, halo=True)
    a.function(lambda x: math.sin(2 * math.pi * x), 0, 1, color="muted", width=style.CURVE)
    for n, dash in ((5, "dotted"), (20, "dashed"), (100, "solid")):
        a.curve(list(zip(XS, B[n])), color="accent", width=style.VECTOR, dash=dash)
    a.label((0.25, 1), "f", pos="above", size="footnotesize", color="muted")
    a.label((0.25, B[5][200]), "n = 5", pos="below", size="scriptsize", color="accent")
    a.caption = r"$B_n f$ for $n = 5, 20, 100$"
    b.axes(0, 1, 0, 0.21, xlabel=r"k/n", ylabel="", xticks=[0.3, 0.5, 1], yticks=[0.1, 0.2], origin=(0, 0),
           over=0.012, halo=True)
    for k, w in enumerate(W[20]):
        if w > 1e-4:
            b.segment((k / 20, 0), (k / 20, w), color="muted", width=2.0)
    for k, w in enumerate(W[100]):
        if w > 1e-4:
            b.point((k / 100, w), color="accent", r=1.0)
    b.label((0.45, W[20][6]), "n = 20", pos="right", size="scriptsize", color="muted")
    b.label((0.55, 0.06), "n = 100", pos="right", size="scriptsize", color="accent")
    b.caption = r"weights at $x = 0.3$"
