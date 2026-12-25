"""N12, Chapter 6, fig:qfrm-beurling-deny. Functions in H_0^1(0, 1) and their moduli.

(a) u = sin(2 pi x) and |u|: the energy int |u'|^2 = 2 pi^2 for both. (b) u = sin(pi x) e^(2 pi i x), drawn by its
real and imaginary parts, and |u| = sin(pi x): q(u) = 5 pi^2 / 2 and q(|u|) = pi^2 / 2. The program checks the four
energies by quadrature of the difference quotients.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 1, 200001)
DX = X[1] - X[0]


def energy(values):
    d = np.diff(values) / DX
    return float(np.sum(np.abs(d) ** 2) * DX)


s2 = np.sin(2 * math.pi * X)
z = np.sin(math.pi * X) * np.exp(2j * math.pi * X)
P2 = math.pi ** 2
assert abs(energy(s2) - 2 * P2) < 1e-6 and abs(energy(np.abs(s2)) - 2 * P2) < 1e-6
assert abs(energy(z) - 5 * P2 / 2) < 1e-6 and abs(energy(np.abs(z)) - P2 / 2) < 1e-6
assert np.max(np.abs(np.abs(z) - np.sin(math.pi * X))) < 1e-12

ALT = ("Two panels on the interval from 0 to 1. (a) The sine wave sin 2 pi x, positive on the first half and "
       "negative on the second, and its modulus, which folds the second half up and has a corner at 1/2; both have "
       "the energy 2 pi squared. (b) The real and imaginary parts of sin(pi x) e^(2 pi i x), the real part rising to "
       "about 0.27 near both ends and falling to -1 in the middle, the imaginary part going from about 0.77 on the "
       "left to -0.77 on the right, and the modulus sin pi x, one smooth arch; the energies are 5 pi squared over 2 "
       "for u and pi squared over 2 for the modulus.")


@figure("n12-qfrm-beurling-deny", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def beurling_deny(a, b):
    a.axes(0, 1, -1.15, 1.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.14, bare="x0.5")
    a.label((0.5, 0), "0.5", pos="below left", size="footnotesize")
    a.function(lambda x: math.sin(2 * math.pi * x), 0, 1, color="series1", dash="dashed")
    a.function(lambda x: abs(math.sin(2 * math.pi * x)), 0, 1, n=401, color="series2")
    a.label((0.75, -1.0), r"u", pos="below", size="scriptsize", color="series1", gap=2)
    a.label((0.75, 1.0), r"|u|", pos="above", size="scriptsize", color="series2", gap=2)
    a.caption = r"$q(u) = q(|u|) = 2\pi^2$"
    b.axes(0, 1, -1.15, 1.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.14, bare="x0.5")
    b.label((0.5, 0), "0.5", pos="below left", size="footnotesize")
    b.function(lambda x: math.sin(math.pi * x) * math.cos(2 * math.pi * x), 0, 1, color="series1",
               dash="dashed")
    b.function(lambda x: math.sin(math.pi * x) * math.sin(2 * math.pi * x), 0, 1, color="series3",
               dash="dashed")
    b.function(lambda x: math.sin(math.pi * x), 0, 1, color="series2")
    b.label((0.5, -1.0), r"\operatorname{Re} u", pos="below", size="scriptsize", color="series1", gap=1)
    b.label((0.4, 0.559), r"\operatorname{Im} u", pos="right", size="scriptsize", color="series3", gap=3)
    b.label((0.5, 1.0), r"|u|", pos="above", size="scriptsize", color="series2", gap=1)
    b.caption = r"$q(u) = \frac52\pi^2$, $q(|u|) = \frac12\pi^2$"
