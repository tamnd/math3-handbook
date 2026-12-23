"""N20, Chapter 6, fig:fper-blowup. A set with infinitely many discs near a point, magnified by 1, 4 and 16.

E is the union of {y < x^2 / 2} and the discs around (0, 2^-j) with the radius 4^-j / 2 for j >= 1. The program checks that the discs
are disjoint and lie above the parabola, and that the area of E_rho outside the half-plane y < 0 in the unit disc decreases.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

DISCS = [(2.0 ** -j, 0.5 * 4.0 ** -j) for j in range(1, 30)]
for (y0, r0), (y1, r1) in zip(DISCS, DISCS[1:]):
    assert y0 - r0 > y1 + r1
for y, r in DISCS:
    x = np.linspace(-r, r, 2001)
    assert np.all(y - np.sqrt(np.maximum(r * r - x * x, 0)) > x * x / 2)


def above(rho):
    """At least the area of E / rho above the line y = 0 in the unit disc."""
    x = np.linspace(-1, 1, 20001)
    under = (rho * x[1:] ** 2 / 2).sum() * 1e-4
    return under + sum(math.pi * (r / rho) ** 2 for y, r in DISCS if y - r < rho)


AREA = [above(4.0 ** -k) for k in range(12)]
assert all(p > q for p, q in zip(AREA, AREA[1:])) and AREA[-1] < 1e-3
ALT = ("Four discs with the same size. The first three show the set near a point with the magnification 1, 4 and 16. The set is the "
       "part under a parabola and a row of small discs above the point. With each step the parabola gets flatter and the small "
       "discs get smaller. The fourth shows the lower half of the disc.")


@figure("n20-fper-blowup", size=(FULL * 0.95, 1.65), panels=4, share=True, alt=ALT)
def draw(*cs):
    for panel, k in zip(cs, (1, 4, 16, None)):
        rho = 0 if k is None else 1 / k
        # the point where the parabola y = rho x^2 / 2 meets the unit circle
        y = 0 if rho == 0 else (-1 + math.sqrt(1 + rho * rho)) / rho
        end = math.atan2(y, math.sqrt(1 - y * y))
        t = np.linspace(end, -math.pi - end, 81)
        x = np.linspace(-math.cos(end), math.cos(end), 41)
        curve = np.stack([x, rho * x * x / 2], axis=1)
        panel.path(np.vstack([np.stack([np.cos(t), np.sin(t)], axis=1), curve]), closed=True, color=None, width=0,
                   fill=tint("accent", 0.85), layer=1)
        panel.path(curve, color="accent", width=1.2)
        if rho:
            for h, r in DISCS:
                if (h + r) / rho < 1 and r / rho > 2e-3:
                    panel.circle((0, h / rho), r / rho, color="accent", width=0.8, fill=tint("accent", 0.85))
        panel.circle((0, 0), 1, color="muted", width=0.7)
        panel.point((0, 0))
        panel.caption = "half-plane" if k is None else rf"$\rho = {'1' if k == 1 else '1/' + str(k)}$"
