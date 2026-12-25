"""C8, Chapter 4, fig:sosc-resonance. The amplitude of the first of two masses, against the rate of the force.

The complex amplitude is (1/(1 - w^2 + i g w) + 1/(3 - w^2 + i g w))/2 with w the rate and g the friction. Without
friction it is (2 - w^2)/((1 - w^2)(3 - w^2)). The program asserts that both agree at g = 0, the zero at sqrt 2, and
the heights of the two peaks with g = 0.1.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R3 = math.sqrt(3)
TOP = 6.0


def amp(w, g):
    return np.abs((1 / (1 - w * w + 1j * g * w) + 1 / (3 - w * w + 1j * g * w)) / 2)


W = np.linspace(0, 3, 3001)
OK = (np.abs(W - 1) > 1e-6) & (np.abs(W - R3) > 1e-6)
assert np.max(np.abs(amp(W[OK], 0) - np.abs((2 - W[OK] ** 2) / ((1 - W[OK] ** 2) * (3 - W[OK] ** 2)))) / amp(W[OK], 0).clip(1)) < 1e-9
assert amp(math.sqrt(2), 0) < 1e-12
F = amp(W, 0.1)
assert 4.9 < F[(W > 0.8) & (W < 1.2)].max() < 5.1 and 2.8 < F[(W > 1.5) & (W < 2)].max() < 3.0

ALT = ("Amplitude against the rate from 0 to 3. The curve without friction goes to infinity at 1 and at 1.73, marked by dashed "
       "lines, and is zero between them at 1.41. The curve with friction follows it, with a peak of height about 5 at 1 and "
       "a peak of height about 2.9 at 1.73.")


@figure("c8-sosc-resonance", size=(4.6, 2.7), aspect="auto", alt=ALT)
def resonance(c):
    c.view(-0.2, 3.4, -0.75, 7.1)
    c.axes(0, 3.12, 0, 6.3, xlabel=r"\Omega", ylabel="", xticks=(1, math.sqrt(2), R3, 3),
           xticklabels=("1", r"\sqrt2", r"\sqrt3", "3"), yticks=(1, 5), zero="", over=0.0)
    for x in (1, R3):
        c.segment((x, 0), (x, 6.2), color="muted", width=style.CTRL, dash="dashed")
    r2 = math.sqrt(2)

    def cross(lo, hi):
        """The place between lo and hi where the undamped amplitude is TOP."""
        up = amp(hi, 0) > amp(lo, 0)
        for _ in range(60):
            m = (lo + hi) / 2
            if (amp(m, 0) > TOP) == up:
                hi = m
            else:
                lo = m
        return lo

    e = 1e-9
    for lo, hi in ((0, cross(0, 1 - e)), (cross(1 + e, r2), r2), (r2, cross(r2, R3 - e)), (cross(R3 + e, 3), 3)):
        c.path([(float(w), float(amp(w, 0))) for w in np.linspace(lo, hi, 160)], color="series1", width=style.VECTOR)
    c.path([(float(w), float(y)) for w, y in zip(W[::6], F[::6])], color="series2", width=style.CURVE)
    c.label((0.86, 3.2), r"\gamma = 0", pos="left", gap=6, color="series1", size="footnotesize")
    c.label((2.02, 1.35), r"\gamma = 0.1", pos="above right", gap=5, color="series2", size="footnotesize")
