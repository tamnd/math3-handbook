"""N24, Chapter 5, fig:layr-equilibrium. The equilibrium density as a band around a curve.

The density solves (K' + 1/2) psi + (integral of psi) = 1. Left: the ellipse with the half axes 2 and 1. Right: the curve
e^(it) - e^(-3it)/9. The program checks 1/(2 pi) and 1/(4 pi) for the ellipse and 3/(4 pi) = .239 at the corners and
3/(8 pi) = .119 in the middle of the sides of the rounded square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 160
T = 2 * np.pi * np.arange(N) / N
WIDTH = 2.6            # the band is WIDTH times the density


def density(z, dz, ddz):
    v = np.abs(dz)
    n = -1j * dz / v
    kappa = (np.conj(dz) * ddz).imag / v ** 3
    d = z[None, :] - z[:, None]                          # y - x
    with np.errstate(divide="ignore", invalid="ignore"):
        k = (d * np.conj(n[:, None])).real / (2 * np.pi * np.abs(d) ** 2)
    k[np.arange(N), np.arange(N)] = -kappa / (4 * np.pi)
    w = v * 2 * np.pi / N
    psi = np.linalg.solve((k + 1) * w[None, :] + 0.5 * np.eye(N), np.ones(N))
    assert abs((psi * w).sum() - 1) < 1e-10 and psi.min() > 0
    return psi, n


E = np.exp(1j * T)
Z1, D1, S1 = 2 * np.cos(T) + 1j * np.sin(T), -2 * np.sin(T) + 1j * np.cos(T), -2 * np.cos(T) - 1j * np.sin(T)
Z2, D2, S2 = E - E ** -3 / 9, 1j * E + E ** -3 / 3 * 1j, -E + E ** -3
P1, N1 = density(Z1, D1, S1)
P2, N2 = density(Z2, D2, S2)
assert abs(P1[0] - 1 / (2 * math.pi)) < 1e-10 and abs(P1[N // 4] - 1 / (4 * math.pi)) < 1e-10
assert abs(P2[N // 8] - 3 / (4 * math.pi)) < 1e-8 and abs(P2[0] - 3 / (8 * math.pi)) < 1e-8
assert abs(P2.max() - 0.239) < 5e-4 and abs(P2.min() - 0.119) < 5e-4

ALT = ("Two closed curves with a shaded band on the outer side. Left: an ellipse. The band is widest at the two ends of the "
       "long axis and half as wide at the ends of the short axis. Right: a square with round corners. The band is widest "
       "at the four corners and half as wide in the middle of the sides.")


@figure("n24-layr-equilibrium", size=(FULL * 0.98, 2.3), panels=2, ratios=(1.55, 1), alt=ALT)
def equilibrium(a, b):
    for c, z, n, psi in ((a, Z1, N1, P1), (b, Z2, N2, P2)):
        z, n, psi = (np.append(v, v[0]) for v in (z, n, psi))
        outer = z + WIDTH * psi * n
        c.region([(p.real, p.imag) for p in np.concatenate([z, outer[::-1]])], color="accent", k=0.6)
        c.curve([(p.real, p.imag) for p in outer], color="accent", width=0.6)
        c.curve([(p.real, p.imag) for p in z], color="ink", width=1.4)
    a.label((2, 0), ".159", pos="left", size="scriptsize", gap=4)
    a.label((0, 1), ".080", pos="below", size="scriptsize", gap=4)
    q = Z2[N // 8]
    b.label((q.real, q.imag), ".239", pos="below left", size="scriptsize", gap=4)
    b.label((Z2[0].real, 0), ".119", pos="left", size="scriptsize", gap=4)
