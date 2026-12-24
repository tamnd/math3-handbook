"""N12, Chapter 12, fig:scat-reflectionless. The transmission probability of the wells -a sech^2 x.

As in alg:scat-transfer, V = -a sech^2 x is replaced on [-20, 20] by its values at the midpoints of 4000 pieces,
the pair (u, u') is carried across each piece by the exact solution for the constant V, and the result is matched to
e^{ikx} on the right and to e^{ikx} + r e^{-ikx} on the left. The curves show |t|^2 against k in (0, 2] for
a = 1 (dashed), a = 2 (solid) and a = 2.5 (dotted). The program checks the result against the exact
|t|^2 = sinh^2(pi k)/(sinh^2(pi k) + cos^2(pi sqrt(1 + 4a)/2)) to 1e-4, and that for a = 2 it is 1 to 1e-4.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, X0, X1 = 4000, -20.0, 20.0
HX = (X1 - X0) / N
MID = X0 + HX * (np.arange(N) + 0.5)
K = np.linspace(0.01, 2.0, 200)


def transfer(a):
    v = -a / np.cosh(MID) ** 2
    m11 = np.ones_like(K, dtype=complex)
    m12 = np.zeros_like(K, dtype=complex)
    m21 = np.zeros_like(K, dtype=complex)
    m22 = np.ones_like(K, dtype=complex)
    for vj in v:
        q = np.sqrt(K ** 2 - vj + 0j)
        c, s = np.cos(q * HX), np.sin(q * HX)
        p11, p12, p21, p22 = c, s / q, -q * s, c
        m11, m12, m21, m22 = p11 * m11 + p12 * m21, p11 * m12 + p12 * m22, p21 * m11 + p22 * m21, p21 * m12 + p22 * m22
    # (u, u')(X1) = (e^{ikX1}, ik e^{ikX1}); the inverse of a matrix of determinant 1 carries it back to X0
    u1, du1 = np.exp(1j * K * X1), 1j * K * np.exp(1j * K * X1)
    u0, du0 = m22 * u1 - m12 * du1, -m21 * u1 + m11 * du1
    amp = (u0 + du0 / (1j * K)) / 2 * np.exp(-1j * K * X0)
    return 1 / np.abs(amp) ** 2


CURVES = {a: transfer(a) for a in (1.0, 2.0, 2.5)}
for a, t2 in CURVES.items():
    exact = np.sinh(np.pi * K) ** 2 / (np.sinh(np.pi * K) ** 2 + np.cos(np.pi * np.sqrt(1 + 4 * a) / 2) ** 2)
    assert np.abs(t2 - exact).max() < 1e-4, (a, np.abs(t2 - exact).max())
assert np.abs(CURVES[2.0] - 1).max() < 1e-4

ALT = ("Against k from 0 to 2, three curves of |t|^2 that all approach 1 for large k. The solid curve for a = 2 is "
       "the constant 1. The dashed curve for a = 1 rises from 0 near k = 0 and is 0.75 at k = 0.4. The dotted "
       "curve for a = 2.5 rises from 0 more steeply and is above 0.98 from k = 0.7 on.")


@figure("n12-scat-reflectionless", size=(FULL, 2.0), aspect="auto", alt=ALT)
def reflectionless(a):
    a.axes(0, 2, 0, 1.15, xlabel="k", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1], over=0.06)
    for amp, col, dash in ((1.0, "series2", "dashed"), (2.0, "series1", "solid"), (2.5, "series3", "dotted")):
        a.curve(list(zip(K.tolist(), CURVES[amp].tolist())), color=col, dash=dash)
    a.label((0.4, float(CURVES[1.0][39])), "a = 1", pos="right", size="scriptsize", color="series2")
    a.label((1.5, 1.0), "a = 2", pos="above", size="scriptsize", color="series1")
    i = int(np.argmin(np.abs(CURVES[2.5] - 0.8)))
    a.label((float(K[i]), 0.8), "a = 2.5", pos="left", size="scriptsize", color="series3")
