"""P7, Chapter 2, fig:dcsn-stein-risk. The risk of the James-Stein rule and of its positive part for d = 3 and d = 10.

|X|^2 is a mixture of chi-squared laws with d + 2K degrees of freedom, where K is a Poisson variable with the mean s/2
and s = |theta|^2. The risk of the James-Stein rule is d - (d-2)^2 E 1/(d-2+2K). For the positive part the program
integrates over the ball |x|^2 < d - 2, where the James-Stein rule has a negative factor. It checks the values of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def poisson(m, n=140):
    w = [math.exp(-m)]
    for k in range(1, n):
        w.append(w[-1] * m / k)
    return w


def chi(r, c, g, n=400):
    v = (np.arange(n) + 0.5) * math.sqrt(c) / n
    dens = 2 * v ** (r - 1) * np.exp(-v * v / 2) * math.exp(-r / 2 * math.log(2) - math.lgamma(r / 2))
    return float(np.sum(g(v * v) * dens)) * math.sqrt(c) / n


def tables(d):
    c = d - 2
    first = [chi(d + 2 * k, c, lambda u: (u - c) ** 2 / u) for k in range(60)]
    second = [chi(d + 2 + 2 * k, c, lambda u: 1 - c / u) for k in range(60)]
    return first, second


def risks(d, s, tab):
    c, w = d - 2, poisson(s / 2)
    stein = d - c * c * sum(p / (c + 2 * k) for k, p in enumerate(w))
    gain = sum(p * (a - 2 * s * b) for p, a, b in zip(w, *tab))
    return stein, stein - gain


SS = {3: np.linspace(0, 20, 81), 10: np.linspace(0, 60, 81)}
RISK = {}
for d, ss in SS.items():
    tab = tables(d)
    RISK[d] = [risks(d, float(s), tab) for s in ss]
    assert all(plus < stein < d for stein, plus in RISK[d])
assert np.allclose(RISK[3][0], (2, 1.6025), atol=2e-3) and np.allclose(RISK[10][0], (2, 1.2577), atol=2e-3)
T10 = tables(10)
for s, r in ((5, 4.78), (10, 6.21), (20, 7.59), (40, 8.62), (100, 9.40)):
    assert abs(risks(10, s, T10)[0] - r) < 0.006

ALT = ("Two graphs over the squared length of the mean. In each one a horizontal line is at the height d, and two "
       "curves rise from a small value at 0 toward this line and stay below it. The dashed curve starts lower than "
       "the solid one and joins it. (a) d = 3, with the starts 2 and 1.6. (b) d = 10, with the starts 2 and 1.26.")


@figure("p7-dcsn-stein-risk", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def stein(a, b):
    for c, d, ticks, yt, top in ((a, 3, [10, 20], [1, 2, 3], 20), (b, 10, [20, 40, 60], [5, 10], 60)):
        c.axes(0, top, 0, 1.08 * d, xlabel="\\lvert\\theta\\rvert^2", ylabel="", xticks=ticks, yticks=yt, over=0.03 * d)
        c.segment((0, d), (top, d), color="ink", width=1.2)
        c.curve([(float(s), r[0]) for s, r in zip(SS[d], RISK[d])])
        c.curve([(float(s), r[1]) for s, r in zip(SS[d], RISK[d])], color="ink", dash="dashed", width=1.0)
    a.caption = "$d = 3$"
    b.caption = "$d = 10$"
