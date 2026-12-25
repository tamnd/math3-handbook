"""G9, Chapter 11, fig:hpri-corrugation. The unit circle after a corrugation with 10, 30 and 100 waves.

The loops are those of eq:hpri-bessel-loop with l = 6 pi. The program checks J(alpha) = 1/3, that each curve has nearly the
length 6 pi, and that the distance to the circle is less than 4 / N.
"""

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * np.pi

L, M = 3 * TAU, 4096
Q = TAU * (np.arange(M) + 0.5) / M
low, high = 0.0, 3.0
for _ in range(60):
    mid = (low + high) / 2
    low, high = (mid, high) if np.cos(mid * np.cos(Q)).mean() > 1 / 3 else (low, mid)
ALPHA = low
assert np.allclose(np.cos(ALPHA * np.cos(Q)).mean(), 1 / 3) and abs(ALPHA - 1.8114) < 1e-4
LOOP = L * np.exp(1j * ALPHA * np.cos(Q))                                  # along + i across
GAMMA = np.append(0, np.cumsum(LOOP - LOOP.mean())) / M
KNOTS = np.arange(M + 1) / M


def corrugated(n, points):
    s = np.arange(points * n + 1) / (points * n)
    e = np.exp(1j * TAU * s)
    u = n * s % 1
    g = np.interp(u, KNOTS, GAMMA.real) + 1j * np.interp(u, KNOTS, GAMMA.imag)
    return e + g * 1j * e / n


for n in (10, 30, 100):
    c = corrugated(n, 400)
    assert abs(abs(np.diff(c)).sum() - L) < 0.1 and abs(abs(c) - 1).max() < 4 / n

ALT = ("Three round closed curves with waves around a dashed circle. The first has ten wide waves, the second thirty "
       "smaller waves, and the third one hundred tiny waves that look like a thick circle.")


@figure("g9-hpri-corrugation", size=(FULL, 1.95), panels=3, alt=ALT)
def corrugation(*axes):
    circle = np.exp(1j * TAU * np.linspace(0, 1, 200))
    for ax, n, points, width in zip(axes, (10, 30, 100), (80, 48, 24), (0.9, 0.7, 0.45)):
        c = corrugated(n, points)
        ax.view(-1.42, 1.42, -1.42, 1.42)
        ax.path(np.stack([c.real, c.imag], axis=1), color="series1", width=width)
        ax.path(np.stack([circle.real, circle.imag], axis=1), color="series2", width=0.7, dash="dashed")
