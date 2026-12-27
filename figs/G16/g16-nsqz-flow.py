"""G16, Chapter 10, fig:nsqz-flow. The downward gradient flow of Phi(y, s) = 3 s^2 - 2 s^3 - 3 y^2 at three times.

The flow has a formula. The program asserts it by differences, and asserts that Phi <= 0 on the boundary of the half
ball, that Phi >= 1/2 on the two points of Gamma, and that the image of the boundary stays below the level 1/2.
"""

import math

import numpy as np

from mhb.figlib import figure

PHI = lambda y, s: 3 * s**2 - 2 * s**3 - 3 * y**2
BETA, G, Y, S = 0.5, 0.5, 1.3, 1.6


def flow(p, tau):
    y, s = p[..., 0], p[..., 1]
    e = math.exp(6 * tau)
    return np.stack([y * e, s / (s + (1 - s) * e)], axis=-1)


p0, h = np.array([0.3, 1.2]), 1e-6
speed = (flow(p0, h) - flow(p0, -h)) / (2 * h)
assert np.allclose(speed, [6 * p0[0], -6 * p0[1] * (1 - p0[1])], atol=1e-6)
side = np.linspace(-1, 1, 81)
EDGE = np.concatenate([np.stack([Y * side, 0 * side], axis=-1), np.stack([0 * side + Y, S * (side + 1) / 2], axis=-1),
                       np.stack([-Y * side, 0 * side + S], axis=-1),
                       np.stack([0 * side - Y, S * (1 - side) / 2], axis=-1)])
assert PHI(*EDGE.T).max() <= 1e-12 and min(PHI(0, G), PHI(0, -G)) >= BETA
TIMES = (0.0, 0.04, 0.08)
for tau in TIMES:
    z = flow(EDGE, tau)
    assert PHI(*z.T).max() < BETA
    assert abs(z[:, 0]).max() < 2.2 and z[:, 1].max() < 2.7 and z[:, 1].max() > G
roots = np.sort(np.roots([-2, 3, 0, -BETA]).real)      # the level 1/2 on the axis y = 0
s = np.linspace(roots[1], roots[2], 121)
half = np.sqrt(np.maximum((3 * s**2 - 2 * s**3 - BETA) / 3, 0))
HILL = np.concatenate([np.stack([half, s], axis=-1), np.stack([-half, s], axis=-1)[::-1]])

ALT = ("Three panels with axes. In each a blue rectangle stands on the horizontal axis, and it is larger from panel to "
       "panel. In each a small gray oval lies inside the rectangle. It has an orange dot at its lowest point and a black "
       "dot in the middle. A second orange dot lies below the horizontal axis.")


@figure("g16-nsqz-flow", size=(5.2, 2.2), panels=3, share=True, alt=ALT)
def draw(*panels):
    for c, tau in zip(panels, TIMES):
        z = flow(EDGE, tau)
        c.region(z, color="series1", k=0.86)
        c.region(HILL, color="muted", k=0.6)
        c.arrow((-2.4, 0), (2.5, 0), color="muted", width=0.5, label="y", pos="below")
        c.arrow((0, -1), (0, 2.95), color="muted", width=0.5, label="s", pos="right")
        c.path(np.concatenate([z, z[:1]]), color="series1", width=1.3)
        c.point((0, G), color="series2", r=2.3)
        c.point((0, -G), color="series2", r=2.3)
        c.point((0, 1), color="ink", r=1.9)
        c.view(-2.5, 2.9, -1.1, 3.3)
        c.caption = rf"$\tau = {tau:g}$"
