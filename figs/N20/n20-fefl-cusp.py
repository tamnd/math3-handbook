"""N20, Chapter 9, fig:fefl-cusp. The surface w^2 = z^3: the real parts of w over a circle, and the area in small balls.

The program checks that one curve closes only after two turns, and that the area in the ball of radius r over pi r^2 is 2.430 for r = 1 and
tends to 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

a = np.linspace(0, 2 * math.pi, 241)
ONE = np.cos(1.5 * a)
w = np.exp(1.5j * a)
assert np.allclose(w**2, np.exp(3j * a)) and np.isclose(w[-1], -w[0]) and np.allclose(ONE, w.real)


def ratio(s):
    """The area over pi r^2 with r^2 = s^2 + s^3."""
    return (2 * s**2 + 3 * s**3) / (s**2 + s**3)


lo, hi = 0.0, 1.0
for _ in range(100):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if m**2 + m**3 < 1 else (lo, m)
assert np.isclose(lo, 0.7549, atol=1e-4) and np.isclose(ratio(lo), 2.430, atol=1e-3) and np.isclose(ratio(1e-7), 2)
s = np.linspace(1e-6, lo, 121)
X = 2.6
AREA = np.stack([X * np.sqrt(s**2 + s**3), ratio(s)], axis=1)
ALT = ("Two panels. (a) Two wavy graphs over the angle from zero to two pi. The first begins at the top and ends at the bottom. The "
       "second is its mirror image and begins at the bottom and ends at the top. They cross three times. (b) A curve over the "
       "radius r from zero to one. It begins at the height two and rises to 2.43. A dashed line at the height one belongs to a "
       "smooth surface.")


@figure("n20-fefl-cusp", size=(FULL * 0.95, 2.3), panels=2, share=False, ratios=[1.55, 1], alt=ALT)
def draw(one, two):
    one.axes(0, 2 * math.pi, -1.2, 1.2, xlabel="", ylabel="", xticks=(2 * math.pi,), xticklabels=("",), yticks=(-1, 1),
             yticklabels=("-r^{3/2}", "r^{3/2}"), over=0.45)
    one.path(np.stack([a, ONE], axis=1), color="series1", width=1.5)
    one.path(np.stack([a, -ONE], axis=1), color="series2", width=1.5)
    one.segment((2 * math.pi, -1.2), (2 * math.pi, 1.2), color="muted", width=0.5, dash="dashed")
    one.label((2 * math.pi, 0), r"2\pi", pos="below right", size="footnotesize", gap=3)
    two.axes(0, X, 0, 2.5, xlabel="r", ylabel="", xticks=(X,), xticklabels=("1",), yticks=(1, 2), over=0.3)
    two.segment((0, 1), (X, 1), color="muted", width=0.8, dash="dashed")
    two.segment((0, 2), (X, 2), color="muted", width=0.5, dash="dashed")
    two.path(AREA, color="series1", width=1.6)
    two.text((X / 2, 1), "smooth surface", pos="below", color="muted", gap=3)
