"""N15, Chapter 9, fig:ochr-fiber. Two fibers of (z, w) -> (z^2 - w, w^2 - z) in the z-plane."""

import numpy as np

from mhb.figlib import FULL, figure


def quartic(a, b):
    return np.array([1, 0, -2 * a, -1, a * a - b])


SIMPLE = [0, 1, (-1 + 1j * np.sqrt(3)) / 2, (-1 - 1j * np.sqrt(3)) / 2]
DOUBLE = [0.5, -0.5 + 1j, -0.5 - 1j]
assert np.allclose(np.polyval(quartic(0, 0), SIMPLE), 0)
assert np.allclose(quartic(-0.25, -0.25), np.poly([0.5, 0.5, -0.5 + 1j, -0.5 - 1j]))
assert np.isclose(np.polyval(np.polyder(quartic(-0.25, -0.25)), 0.5), 0)
assert all(abs(np.polyval(np.polyder(quartic(0, 0)), z)) > 0.5 for z in SIMPLE)

ALT = ("Two panels, each with a plane and its two axes. On the left there are four points: 0, 1 and two points on the "
       "left, one above and one below. On the right there are three points: one on the horizontal axis with a ring "
       "around it and the number 2, and two on the left with the number 1.")


@figure("n15-ochr-fiber", size=(FULL, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.axes(-1.2, 1.6, -1.35, 1.35, xlabel="", ylabel="", xticks=[], yticks=[], over=0.05, zero="")
    names = [("0", "below right"), ("1", "below"), (r"\omega", "left"), (r"\bar\omega", "left")]
    for z, (t, pos) in zip(SIMPLE, names):
        a.point((np.real(z), np.imag(z)), color="accent", r=2.6)
        a.label((np.real(z), np.imag(z)), t, pos=pos, size="footnotesize", gap=5)
    for z, n in zip(DOUBLE, (2, 1, 1)):
        q = (np.real(z), np.imag(z))
        b.point(q, color="accent", r=2.6)
        b.label(q, str(n), pos="above" if n == 2 else "left", size="footnotesize", gap=9 if n == 2 else 5)
    b.circle((0.5, 0), 0.13, color="accent", width=0.9)
    a.caption = "four simple points"
    b.caption = "one point counts twice"
