"""N15, Chapter 11, fig:berg-circles. The circles of the proof of Lewy's theorem and the plane of omega.

The program checks for the example of the text that the integral over a circle plus pi t^2 is a holomorphic function of t + is.
"""

import numpy as np

from mhb.figlib import WIDE, figure

theta = 2 * np.pi * np.arange(256) / 256


def check(s, t):
    """Integral over |z|^2 = s of u = zbar t + (i/2) z zbar^2, a solution for the right side t."""
    z = np.sqrt(s) * np.exp(1j * theta)
    u = np.conj(z) * t + 0.5j * z * np.conj(z) ** 2
    return np.mean(u * 1j * z) * 2 * np.pi


z0, t0 = 0.3 + 0.2j, 0.4
# d/dzbar u - i z d/dt u = t + i z zbar - i z zbar
assert np.isclose((t0 + 1j * z0 * np.conj(z0)) - 1j * z0 * np.conj(z0), t0)
for s in (0.1, 0.5, 1.0):
    for t in (-0.7, 0.2):
        assert np.isclose(check(s, t) + np.pi * t * t, np.pi * (t + 1j * s) ** 2)

RADII = [np.sqrt(k / 5) for k in range(1, 6)]
ALT = ("Two pictures. Left: the plane of z with five circles around 0 that lie closer together on the outside. The outer "
       "one is marked |z|^2 = S. Right: a plane with a horizontal axis t and a vertical axis s. A filled rectangle stands "
       "on the axis t from minus tau to tau and goes up to the height S. Its lower side is thick.")


@figure("n15-berg-circles", size=(WIDE * 0.95, 2.3), panels=2, alt=ALT)
def circles(a, b):
    a.view(-1.3, 1.3, -1.2, 1.35)
    a.axes(-1.15, 1.15, -1.15, 1.15, xlabel="", ylabel="", xticks=(), yticks=(), zero="", over=0.08)
    for r in RADII:
        a.circle((0, 0), r, color="accent", width=1.0)
    a.label((np.sqrt(0.5), np.sqrt(0.5)), r"\lvert z \rvert^2 = S", pos="above right", size="footnotesize", gap=3)
    b.view(-1.3, 1.3, -1.2, 1.35)
    b.region([(-0.95, 0), (0.95, 0), (0.95, 1), (-0.95, 1)], color="ink", k=0.85)
    b.axes(-1.15, 1.15, -0.35, 1.15, xlabel="t", ylabel="s", xticks=(), yticks=(), zero="", over=0.08)
    b.path([(-0.95, 0), (0.95, 0)], color="accent", width=2.0)
    b.label((-0.95, 0), r"-\tau", pos="below", size="footnotesize", gap=4)
    b.label((0.95, 0), r"\tau", pos="below", size="footnotesize", gap=4)
    b.label((-0.55, 1), "s = S", pos="above", size="footnotesize", gap=3)
    a.caption, b.caption = r"the plane of $z$", r"the plane of $\omega = t + is$"
