"""G9, Chapter 11, fig:hpri-turning. Four regular closed curves with the turning numbers 0, 1, 2 and -1.

Each panel has a curve with eight tangent directions and, below it, the angle of the tangent loop divided by 2 pi,
as a function of s from 0 to 1. The program computes the change of the angle and checks the turning numbers.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 480
S = np.arange(N + 1) / N
E = np.exp(2j * np.pi * S)

CURVES = [(0, np.sin(2 * np.pi * S) + 0.62j * np.sin(4 * np.pi * S)), (1, E.real + 0.68j * E.imag + 0.12 * (E ** 2).real),
          (2, (0.5 * E + 0.75 * E ** 2 + 0.25) * 0.86), (-1, 0.85 * np.conj(E))]

ALT = ("Four panels. The first has a figure eight, the second an oval, the third a curve with a small loop inside, and the fourth a circle "
       "with arrows that run clockwise. Below each curve is a graph. It starts and ends at the same height in the first panel, rises by one, "
       "rises by two, and falls by one.")


def angle(c):
    """The angle of the derivative divided by 2 pi, continuous, with its first value in [0, 1)."""
    d = np.roll(c[:-1], -1) - np.roll(c[:-1], 1)
    d = np.append(d, d[0])
    u = np.append(0, np.cumsum(np.angle(d[1:] / d[:-1]))) / (2 * np.pi)
    return d / abs(d), u


for k, c in CURVES:
    assert np.allclose(c[0], c[-1]) and np.allclose(angle(c)[1][-1], k)


@figure("g9-hpri-turning", size=(FULL, 2.5), panels=4, alt=ALT)
def turning(*panels):
    for ax, (k, c) in zip(panels, CURVES):
        ax.view(-1.35, 1.3, -4.15, 1.2)
        ax.path([(z.real, z.imag) for z in c], color="series1", width=1.2, closed=True)
        d, u = angle(c)
        for i in range(0, N, N // 8):
            ax.arrow((c[i].real, c[i].imag), (c[i].real + 0.42 * d[i].real, c[i].imag + 0.42 * d[i].imag), color="series2", width=0.8)
        ax.point((c[0].real, c[0].imag), color="ink", r=1.8)
        x0, y0, w, h = -0.9, -3.35, 1.95, 0.78
        for v in (-1, 0, 1, 2):
            ax.path([(x0, y0 + h * v), (x0 + w, y0 + h * v)], color="muted" if v == 0 else "light", width=0.4)
            ax.label((x0, y0 + h * v), str(v), pos="left", size="scriptsize")
        ax.path([(x0, y0 - h), (x0, y0 + 2 * h)], color="muted", width=0.4)
        ax.path([(x0 + w * s, y0 + h * v) for s, v in zip(S[::4], u[::4])], color="series2", width=1.2)
