"""P8, Chapter 7, fig:mci-golden. Both sides of the Golden-Thompson inequality for e^{sA} and e^{sB}.

The program computes the traces of e^{sA} e^{sB} and e^{s(A+B)} by eigenvectors for A = diag(1, -1) and B with the rows
(0, 1) and (1, 0). It checks the closed forms 2 cosh(s)^2 and 2 cosh(sqrt(2) s), the values 4.762 and 4.356 at s = 1,
and that the difference divided by s^4 is near 1/3 for a small s.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B = np.diag([1.0, -1.0]), np.array([[0.0, 1.0], [1.0, 0.0]])
S = np.linspace(0, 1.6, 81)


def exp(m):
    d, q = np.linalg.eigh(m)
    return (q * np.exp(d)) @ q.T


PRODUCT = np.array([np.trace(exp(s * A) @ exp(s * B)) for s in S])
SUM = np.array([np.trace(exp(s * (A + B))) for s in S])
assert np.allclose(PRODUCT, 2 * np.cosh(S) ** 2, rtol=1e-12)
assert np.allclose(SUM, 2 * np.cosh(math.sqrt(2) * S), rtol=1e-12)
assert np.all(PRODUCT[1:] > SUM[1:])
assert np.allclose([PRODUCT[50], SUM[50]], [4.762, 4.356], atol=5e-4) and math.isclose(S[50], 1)
assert math.isclose((2 * math.cosh(0.05) ** 2 - 2 * math.cosh(math.sqrt(2) * 0.05)) / 0.05**4, 1 / 3, rel_tol=1e-2)

ALT = ("Two curves over s from 0 to 1.6 that start together at 2. The dashed curve is above the solid one, and the "
       "gap is not visible below s = 0.5 and grows to about 3.6 at s = 1.6.")
assert math.isclose(PRODUCT[-1] - SUM[-1], 3.6, abs_tol=0.05)


@figure("p8-mci-golden", size=(0.85 * FULL, 1.7), aspect="auto", alt=ALT)
def golden(c):
    c.axes(0, 1.6, 0, 13.5, xlabel="$s$", ylabel="", xticks=[0.5, 1, 1.5], yticks=[2, 4, 8, 12], over=0.4 / 8, zero="")
    c.curve([(float(s), float(v)) for s, v in zip(S, SUM)], color="accent", width=1.3)
    c.curve([(float(s), float(v)) for s, v in zip(S, PRODUCT)], color="ink", width=0.9, dash="dashed")
    c.label((1.42, float(np.interp(1.42, S, PRODUCT))), r"\operatorname{tr}(e^{sA} e^{sB})", pos="left",
            size="footnotesize", gap=6)
    c.label((1.44, float(np.interp(1.44, S, SUM))), r"\operatorname{tr} e^{s(A+B)}", pos="below right",
            size="footnotesize", gap=3)
