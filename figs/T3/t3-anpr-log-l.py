"""T3, Chapter 5, fig:anpr-log-l. The real part of log L(s, chi) for the four characters modulo 5 and 1 < s <= 2.

The real part of log L is log |L|. The program checks that chi and its conjugate give the same values, that the curves of
chi_0 passes every height near s = 1, and that the other curves have the limits log |L(1, chi)|."""

from math import log

import numpy as np

from _anch import MOD5, by_powers, lvalue
from mhb.figlib import FULL, figure

CHI, BAR, ZERO = by_powers(5, 2, 1j), by_powers(5, 2, -1j), [0, 1, 1, 1, 1]


def height(s, v):
    return np.log(np.abs(lvalue(s, v)))


S = 1 + np.linspace(1e-6, 1, 121)
S0 = 1 + np.geomspace(0.8 / np.exp(3), 1, 121)
A, B, C0 = height(S, CHI), height(S, MOD5), height(S0, ZERO)
assert np.abs(A - height(S, BAR)).max() < 1e-9
assert height([1 + 1e-6], ZERO)[0] > 13 and abs(B[0] - log(0.430409)) < 1e-4
LIM = float(A[0])
assert abs(LIM - log(abs(sum(CHI[n % 5] / n for n in range(1, 200001))))) < 1e-4
ALT = ("Three curves for s from 1 to 2. The solid curve of the principal character falls from above 3 near s = 1 to about "
       "0.46 at s = 2. The dashed curve of the two complex characters goes from about %.2f to %.2f. The dotted curve of the "
       "real character goes from -0.84 to %.2f. Both have a dot at their limit at s = 1." % (LIM, A[-1], B[-1]))
print(ALT)


@figure("t3-anpr-log-l", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def log_l(c):
    c.axes(1, 2, -1, 3.2, xlabel="s", ylabel="", xticks=[1, 1.25, 1.5, 1.75, 2], xticklabels=["1", "1.25", "1.5", "1.75", "2"],
           yticks=[-1, 0, 1, 2, 3], origin=(1, -1), over=0.04, zero="")
    c.construction((1, 0), (2, 0))
    c.curve(list(zip(S0, C0)), color="series1", dash="solid", width=1.2)
    c.curve(list(zip(S, A)), color="series2", dash="dashed", width=1.2)
    c.curve(list(zip(S, B)), color="series3", dash="dotted", width=1.2)
    c.point((1, LIM), color="series2", r=1.7)
    c.point((1, float(B[0])), color="series3", r=1.7)
    c.label((1.16, float(height([1.16], ZERO)[0])), r"\chi_0", pos="above right", color="series1", size="small")
    c.label((1.2, float(height([1.2], CHI)[0])), r"\chi,\ \bar\chi", pos="above", color="series2", size="small")
    c.label((1.2, float(height([1.2], MOD5)[0])), r"\chi_5", pos="below right", color="series3", size="small")
