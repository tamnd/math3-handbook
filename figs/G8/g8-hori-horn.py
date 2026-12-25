"""G8, Chapter 6, fig:hori-horn.

The surface of revolution of radius e^{-r} for 0 <= r <= 3, with the metric dr^2 + e^{-2r} dtheta^2. Its height is the
integral of sqrt(1 - e^{-2s}) from 0 to r, which is arcosh(e^r) - sqrt(1 - e^{-2r}). The axis is horizontal. The circles
at r = 0, 0.5, 1, 1.5 and 2 have the lengths 2 pi e^{-r}.

The program checks the height by a sum, and the lengths 6.28, 3.81, 2.31, 1.40 and 0.85.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from mhb.figlib import WIDE, figure


def height(r):
    return math.acosh(math.exp(r)) - math.sqrt(1 - math.exp(-2 * r))


n = 100000
assert abs(sum(math.sqrt(1 - math.exp(-6 * (i + 0.5) / n)) * 3 / n for i in range(n)) - height(3)) < 1e-6
LOOPS = ((0.0, "0", "6.28"), (0.5, "0.5", "3.81"), (1.0, "1", "2.31"), (1.5, "1.5", "1.40"), (2.0, "2", "0.85"))
for r, _, text in LOOPS:
    assert f"{2 * math.pi * math.exp(-r):.2f}" == text


def horn(r, t):
    return np.array([height(r), math.exp(-r) * math.cos(t), math.exp(-r) * math.sin(t)])


ALT = ("A horn that lies on its side and gets thinner to the right. Five circles go around it. They become smaller from "
       "left to right, and each one has its value of r below it.")


@figure("g8-hori-horn", size=(WIDE, 2.2), view=(-68, 14), alt=ALT)
def picture(ax):
    s = Scene(ax)
    # r = 3 u^2: small cells near the rim, where the surface bends most
    s.surface(grid(lambda u, t: horn(3 * u * u, t), 0, 1, 0, 2 * math.pi, 26, 56), color="light", width=0.05,
              k=(0.3, 0.95))
    ts = np.linspace(0, 2 * math.pi, 169)
    for r, _, _ in LOOPS:
        s.curve([horn(r, t) for t in ts], bias=0.06, color="accent", width=1.3)
    s.draw()
    for r, name, _ in LOOPS:
        ax.label(horn(r, -math.pi / 2), name if r else "r = 0",
                 pos="below right" if r == 0.5 else "below", size="footnotesize", gap=6 if r == 0.5 else 4)
