"""G6, Chapter 4, fig:hodg-bump. A cut off pole, its correction, and the harmonic difference, on the square torus.

All three functions are drawn along the line y = 0.12 for x from -1/2 to 1/2. The cutoff function chi is 1 for
|z| <= 0.15 and 0 for |z| >= 0.48, with a smooth step between. The harmonic function Re v = Re zeta(z) - pi x is known by
ex:hodg-second-kind-torus, so the correction is Re u = Re(chi/z) - Re v. The program checks that Re u is harmonic near p
by its mean over circles, where chi = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def dipole(z):
    """Re zeta(z) - pi x for the lattice Z + iZ, by the series of cotangents over the rows of the lattice."""
    z = np.asarray(z, dtype=complex)
    s = 1 / np.tan(math.pi * z)
    for n in range(1, 9):
        s = s + 1 / np.tan(math.pi * (z + 1j * n)) + 1 / np.tan(math.pi * (z - 1j * n))
    return math.pi * s.real


# the function has both periods, and it is Re(1/z) near 0
for z in (0.31 + 0.12j, -0.2 + 0.4j, 0.45 - 0.33j):
    assert abs(dipole(z) - dipole(z + 1)) < 1e-9 and abs(dipole(z) - dipole(z + 1j)) < 1e-9
    e = 0.01 * z / abs(z)
    assert abs(dipole(e) - (1 / e).real) < 0.05
    # and a direct sum over a symmetric square of the lattice agrees
    d = 1 / z + sum(1 / (z - w) + 1 / w + z / w ** 2 for m in range(-60, 61) for n in range(-60, 61)
                    if (w := complex(m, n)) != 0)
    assert abs(dipole(z) - (d.real - math.pi * z.real)) < 1e-2

R0, R1, Y = 0.15, 0.48, 0.12


def chi(r):
    t = np.clip((np.asarray(r, dtype=float) - R0) / (R1 - R0), 0, 1)
    f = np.exp(-1 / np.maximum(1 - t, 1e-9))
    g = np.exp(-1 / np.maximum(t, 1e-9))
    return f / (f + g)


def cut(z):
    return (chi(np.abs(z)) / z).real


def corr(z):
    return cut(z) - dipole(z)


C = 0.05 * np.exp(2j * math.pi * np.arange(64) / 64)
for w in (0.05 + 0.03j, -0.04 + 0.06j):
    assert abs(np.mean(corr(w + C)) - corr(np.array(w))) < 1e-9
XS = np.linspace(-0.5, 0.5, 241)
Z = XS + 1j * Y

ALT = ("Three graphs over the same interval. (a) A curve with a deep valley on the left of 0 and an equally high "
       "peak on the right, equal to 0 near both ends. (b) A smooth wave of small height. (c) The difference: almost "
       "the same valley and peak, and then a smooth return to 0 at the ends.")


@figure("g6-hodg-bump", size=(FULL * 0.95, 1.7), panels=3, aspect="auto", alt=ALT)
def plot(a, b, c):
    for ax, f, name, col in ((a, cut, r"\operatorname{Re}(\chi / z)", "series1"),
                             (b, corr, r"\operatorname{Re} u", "series2"),
                             (c, dipole, r"\operatorname{Re} v", "series3")):
        ax.axes(-0.5, 0.5, -4.6, 4.6, xlabel="x", ylabel="", xticks=[-0.5, 0.5], xticklabels=[r"-\frac12", r"\frac12"],
                yticks=[4], over=0.2, bare=("0", "x-0.5"))
        ax.curve(list(zip(XS, f(Z))), color=col, width=1.1)
        ax.label((-0.29, 3.2), name, pos="center", size="footnotesize", color=col)
