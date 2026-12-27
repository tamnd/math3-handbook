"""N24, Chapter 11, fig:gkrn-homotopy. The curves of a_s(z) = z^2 (1 + 1/(2z))^s for s = 1, 1/2 and 0.

The power is that of the main branch of the logarithm, since 1 + 1/(2z) has a positive real part on the unit circle. The
program checks that each curve of 101 values of s goes twice around 0 and stays away from 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 2 * math.pi * np.arange(481) / 480
Z = np.exp(1j * T)
assert (1 + 1 / (2 * Z)).real.min() > 0.49


def curve(s):
    return Z ** 2 * np.exp(s * np.log(1 + 1 / (2 * Z)))


assert np.allclose(curve(1), Z ** 2 + Z / 2)
for _s in np.linspace(0, 1, 101):
    _w = curve(_s)
    assert abs(np.angle(_w[1:] / _w[:-1]).sum() / (2 * math.pi) - 2) < 1e-9
    assert abs(_w).min() > 0.499


def xy(z):
    return [(w.real, w.imag) for w in z]


ALT = ("Three closed curves around 0. The curve for s = 1 has a large outer loop and a small inner loop that meet at the left. For "
       "s = 1/2 the two loops are closer to each other. For s = 0 both loops lie on the unit circle.")


@figure("n24-gkrn-homotopy", size=(FULL * 0.62, 2.8), alt=ALT)
def picture(c):
    c.axes(-1.4, 1.8, -1.45, 1.45, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           over=0.12, zero="")
    c.polyline(xy(curve(1)), color="series1", width=1.2)
    c.polyline(xy(curve(0.5)), color="series2", width=1.0)
    c.polyline(xy(curve(0)), color="ink", width=1.0, dash="dashed")
    c.point((0, 0), color="ink", r=1.8)
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=3)
    w = curve(1)[40]
    c.label((w.real, w.imag), "s = 1", pos="above right", size="scriptsize", color="series1", gap=3)
    for s, name, color, i, place in ((0.5, r"s = \frac12", "series2", 455, (1.55, -1.0)), (0, "s = 0", "ink", 448, (1.2, -1.33))):
        w = curve(s)[i]
        assert abs(w) > 0.99
        c.segment((w.real, w.imag), (place[0] - 0.03, place[1] + 0.12), color=color, width=0.5)
        c.label(place, name, pos="center", size="scriptsize", color=color)
