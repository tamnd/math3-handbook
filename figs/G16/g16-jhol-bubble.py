"""G16, Chapter 9, fig:jhol-bubble. The energy of the conics xy = eps z^2 in discs, and a sphere with a thin neck.

The program asserts that the formula for the energy agrees with the integral of the Fubini-Study density of the map
[zeta^2 : eps : zeta], that the total is 2 pi, and that the two steps have the height 1. In (b) the profile is
y^2 = 2 sqrt(x^2 + d^2) - x^2, and the program asserts that it tends to the two unit circles around -1 and 1.
"""

import math

import numpy as np

from mhb.figlib import figure

energy = lambda x, e: (2 * np.exp(4 * x) + np.exp(2 * x)) / (np.exp(4 * x) + np.exp(2 * x) + e * e)
LOGS = (-9, -7, -5, -3)
g, c = np.polynomial.legendre.leggauss(400)


def direct(x, e):
    """The energy divided by pi, from the density (|f|^2 |f'|^2 - |<f, f'>|^2) / |f|^4 with r = e^y."""
    y = x + (g - 1) * 15
    r = np.exp(y)
    f, d = np.stack([r**2, 0 * r + e, r]), np.stack([2 * r, 0 * r, 0 * r + 1])
    n = np.sum(f * f, axis=0)
    dens = (n * np.sum(d * d, axis=0) - np.sum(f * d, axis=0)**2) / n**2
    return float(np.sum(c * 15 * dens * 2 * r * r))


for k in LOGS:
    e = math.exp(k)
    for x in (k - 1, k, k / 2, 0, 2):
        assert math.isclose(direct(x, e), energy(x, e), rel_tol=1e-6)
    assert math.isclose(energy(9.0, e), 2, abs_tol=1e-6)
    assert abs(energy(k / 2, e) - 1) < 0.11 and abs(energy(float(k), e) - 0.5) < 0.01


def profile(d, n=241):
    end = math.sqrt(2 + 2 * math.sqrt(1 + d * d))   # the zero of y^2
    u = np.linspace(-1, 1, n)
    x = end * np.sin(math.pi / 2 * np.sign(u) * u * u)   # dense near 0 and near the two ends
    y2 = 2 * np.sqrt(x * x + d * d) - x * x
    assert y2.min() > -1e-9
    return x, np.sqrt(np.maximum(y2, 0))


x, y = profile(1e-9)
assert np.allclose((np.abs(x) - 1)**2 + y**2, 1, atol=1e-6)

COL, DASH = ("series1", "series2", "series3", "series4"), ("solid", "dashed", "dash dot", "densely dashed")
ALT = ("Two panels. On the left four curves over the x axis. They leave the height 0 near x equal to minus 9, minus 7, "
       "minus 5 and minus 3, rise to the height 1, and rise together from 1 to 2 near x equal to 0. On the right a "
       "surface of two round parts joined by a thin neck, then an arrow down, then two spheres that touch in the "
       "point o.")


@figure("g16-jhol-bubble", size=(5.3, 2.5), panels=2, share=False, ratios=(1.75, 1), aspect="auto", alt=ALT)
def draw(a, b):
    t = np.linspace(-11, 3, 281)
    a.axes(-11, 3, 0, 2, xlabel="x", ylabel="", xticks=LOGS + (0,), yticks=(), over=0.7, zero="", origin=(-11, 0))
    for h in (1, 2):
        a.path([(-11, h), (3, h)], color="light", width=0.5)
        a.label((-11, h), str(h), pos="left", size="footnotesize", gap=2.6)
    for k, col, d in zip(LOGS, COL, DASH):
        a.path(np.stack([t, energy(t, math.exp(k))], axis=-1), color=col, width=1.2, dash=d)
        a.label((k, 1.22), rf"e^{{{k}}}", pos="center", color=col, size="footnotesize")
    a.label((-10.4, 1.22), r"\varepsilon =", pos="center", size="footnotesize")
    a.view(-11.9, 4.3, -0.35, 2.4)
    a.caption = r"the energy divided by $\pi$"
    b.aspect = "equal"
    for up, d in ((3.3, 0.04), (0.0, 1e-9)):
        x, y = profile(d)
        rim = np.concatenate([np.stack([x, up + y], axis=-1), np.stack([x[::-1], up - y[::-1]], axis=-1)])
        b.region(rim, color="series1", k=0.82, edge="series1", width=1.1)
        b.path(np.stack([x, up - 0.25 * y], axis=-1), color="series1", width=0.6)
        b.path(np.stack([x, up + 0.25 * y], axis=-1), color="series1", width=0.5, dash="dashed")
    b.arrow((0, 2.1), (0, 1.25), color="ink", width=0.9)
    b.label((0.1, 1.68), r"\varepsilon \to 0", pos="right")
    b.point((0, 0), color="series2", r=2.2)
    b.label((0, -0.45), "o", pos="below", color="series2")
    b.view(-2.2, 2.2, -1.2, 4.5)
    b.caption = "the neck"
