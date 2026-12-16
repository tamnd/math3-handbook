"""N5, Chapter 13, fig:ell-wp-real.

The Weierstrass function of the square lattice spanned by 1 and i. Panel (a): wp(x) for 0 < x < 1. It is real, falls
from +infinity to its least value e1 = wp(1/2) and rises again. Panel (b): wp(x + i/2) for 0 <= x <= 1. It is real too,
rises from e3 = wp(i/2) to e2 = wp((1 + i)/2) = 0 and falls back. For this lattice e1 = -e3 = 6.8752 and e2 = 0.

The method: wp is summed over the lattice points m + k i with max(|m|, |k|) <= 60, with the terms of w and -w taken
together; by the bound of the chapter the error is below 0.01 for |z| <= 1, much less than the width of a line. The
program checks that the values on both lines are real up to 0.001, that e1, e2, e3 have the stated values, and that
wp'^2 = 4 wp^3 - g2 wp with g2 = 4 e1^2 at a few points.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 60
M, K = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1))
W = (M + 1j * K).ravel()
W = W[W != 0]


def wp(z):
    z = np.asarray(z, complex)[..., None]
    return (1 / z[..., 0] ** 2 + np.sum(1 / (z - W) ** 2 - 1 / W ** 2, axis=-1))


def dwp(z):
    z = np.asarray(z, complex)[..., None]
    return -2 / z[..., 0] ** 3 - 2 * np.sum(1 / (z - W) ** 3, axis=-1)


E1, E2, E3 = wp(0.5).real, wp(0.5 + 0.5j).real, wp(0.5j).real
assert abs(E1 - 6.8752) < 1e-3 and abs(E2) < 1e-3 and abs(E3 + E1) < 1e-6
G2 = 4 * E1 ** 2
for z in (0.2 + 0.1j, 0.3 - 0.25j, 0.45 + 0.4j):
    assert abs(dwp(z) ** 2 - (4 * wp(z) ** 3 - G2 * wp(z))) < 1e-2 * (1 + abs(dwp(z)) ** 2)
XA = np.linspace(0.045, 0.955, 183)
YA = wp(XA)
XB = np.linspace(0, 1, 201)
YB = wp(XB + 0.5j)
assert np.max(np.abs(YA.imag)) < 1e-9 and np.max(np.abs(YB.imag)) < 1e-3
assert np.all(np.diff(YA.real[XA <= 0.5]) < 0)

ALT = ("Two panels. On the left, a U-shaped graph over the interval from 0 to 1 that comes down from the top near 0, "
       "has its lowest point 6.88 at x = 1/2 and goes up again near 1. On the right, a graph over the interval from 0 "
       "to 1 that starts at -6.88, rises to 0 at x = 1/2 and falls back to -6.88 at x = 1.")


SX, SA, SB = 2.6, 1 / 20, 1 / 3.5


@figure("n5-ell-wp-real", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def wp_real(a, b):
    a.view(-0.5, 3.0, -0.3, 2.75)
    a.axes(0, SX, 0, 2.5, xlabel="x", ylabel="", xticks=[SX / 2, SX], yticks=[0.5, 1, 1.5, 2],
           xticklabels=["1/2", "1"], yticklabels=["10", "20", "30", "40"], over=0.15)
    a.curve([(SX * x, SA * y) for x, y in zip(XA, YA.real) if SA * y <= 2.6])
    a.helper((SX / 2, 0), (SX / 2, SA * E1))
    a.point((SX / 2, SA * E1), r"e_1", pos="above")
    a.caption = r"$\wp(x)$ on the real axis"
    b.view(-0.5, 3.2, -2.25, 0.55)
    b.axes(0, SX, -2.05, 0.3, xlabel="x", ylabel="", xticks=[SX / 2, SX], yticks=[-6 * SB, -4 * SB, -2 * SB],
           xticklabels=["1/2", "1"], yticklabels=["-6", "-4", "-2"], over=0.4)
    b.curve([(SX * x, SB * y) for x, y in zip(XB, YB.real)])
    b.point((0, SB * E3), r"e_3", pos="below right")
    b.point((SX / 2, SB * E2), r"e_2", pos="above")
    b.caption = r"$\wp(x + i/2)$ on the line through $i/2$"
