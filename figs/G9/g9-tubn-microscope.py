"""G9, Chapter 5, fig:tubn-microscope. A map near the zero section at three scales.

f(z, y) = (z + 0.15 y + 0.3 y^2, a(z) y + 0.18 y^2 cos(1.3 z)) with a(z) = 1 + 0.25 sin(2 z), and
f_t(z, y) = (f_1(z, t y), f_2(z, t y)/t) for t = 1, 1/3 and 0. In the drawing the normal direction is upright. The program
checks that f fixes the line y = 0, that the determinant of the derivative is positive for |y| <= 1, and that f_t tends to f_0.
"""

import numpy as np

from mhb.figlib import FULL, figure

B, C2, D = 0.15, 0.3, 0.18


def a(z):
    return 1 + 0.25 * np.sin(2 * z)


def f(z, y, t):
    """The two components of f_t. The first one is not enlarged: S stays as it is."""
    w = t * y
    return np.stack([z + B * w + C2 * w ** 2, a(z) * y + D * t * y ** 2 * np.cos(1.3 * z)], axis=-1)


Z, Y = np.linspace(-1.6, 1.6, 121), np.linspace(-1, 1, 41)
ZZ, YY = np.meshgrid(Z, Y)
e = 1e-5
DZ, DY = (f(ZZ + e, YY, 1) - f(ZZ - e, YY, 1)) / (2 * e), (f(ZZ, YY + e, 1) - f(ZZ, YY - e, 1)) / (2 * e)
assert (DZ[..., 0] * DY[..., 1] - DZ[..., 1] * DY[..., 0]).min() > 0.2
assert np.allclose(f(Z, 0 * Z, 1), np.stack([Z, 0 * Z], axis=1))
assert np.allclose(f(ZZ, YY, 1e-7), f(ZZ, YY, 0), atol=1e-6)

ALT = ("Three panels, each with a straight level line and a grid around it. On the left, the grid lines that cross the level line "
       "are bent. In the middle, they are bent less. On the right, they are straight and upright.")


@figure("g9-tubn-microscope", size=(FULL, 1.45), panels=3, alt=ALT)
def microscope(*axes):
    for ax, t in zip(axes, (1, 1 / 3, 0)):
        ax.view(-1.85, 2.15, -1.3, 1.6)
        for y in (-1, -0.5, 0.5, 1):
            ax.path(f(Z, np.full_like(Z, y), t), color="muted", width=0.6)
        for z in np.linspace(-1.6, 1.6, 13):
            ax.path(f(np.full_like(Y, z), Y, t), color="series2", width=0.8)
        ax.path(f(Z, 0 * Z, t), color="series1", width=1.6)
