"""N24, Chapter 11, fig:gkrn-jump. The arcs e^{i beta t}, 0 < t < 2 pi, with the segment from e^{2 pi i beta} to 1.

The program adds the angles along the arc and along the segment for beta = 0.35 and 0.65 and checks the winding numbers 0
and 1. For beta = 1/2 it checks that the segment contains 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BETAS = (0.35, 0.5, 0.65)
T = 2 * math.pi * np.arange(181) / 180


def closed(beta):
    arc = np.exp(1j * beta * T)
    s = np.arange(1, 181) / 180
    return np.concatenate([arc, (1 - s) * arc[-1] + s])


def turns(w):
    return np.angle(w[1:] / w[:-1]).sum() / (2 * math.pi)


assert abs(turns(closed(0.35))) < 1e-9 and abs(turns(closed(0.65)) - 1) < 1e-9
assert abs(closed(0.5)).min() < 1e-12

ALT = ("Three panels with an arc of the unit circle that starts at 1, runs in the positive direction, and is closed by a dashed "
       "segment. Left: the arc is shorter than a half circle, and 0 is outside. Middle: a half circle, and 0 is on the "
       "segment. Right: the arc is longer than a half circle, and 0 is inside.")


@figure("n24-gkrn-jump", size=(FULL * 0.95, 2.1), panels=3, alt=ALT)
def jump(*panels):
    for c, beta in zip(panels, BETAS):
        w = closed(beta)
        arc = [(z.real, z.imag) for z in w[:181]]
        c.view(-1.4, 1.5, -1.2, 1.25)
        c.region(arc, color="series1", k=0.88)
        c.polyline(arc, color="series1", width=1.3)
        c.arrow(arc[88], arc[93], color="series1", width=1.3)
        c.polyline([arc[-1], (1, 0)], color="series2", width=1.1, dash="dashed")
        c.arrow(tuple(0.75 * p + 0.25 * q for p, q in zip(arc[-1], (1, 0))),
                tuple(0.65 * p + 0.35 * q for p, q in zip(arc[-1], (1, 0))), color="series2", width=1.1)
        c.point((0, 0), color="ink", r=1.8)
        c.label((0, 0), "0", pos="above", size="footnotesize", gap=3)
        c.point((1, 0), color="series1", r=1.8)
        c.label((1, 0), "1", pos="right", size="footnotesize", gap=3)
        c.point(arc[-1], color="series1", r=1.8)
        c.label(arc[-1], r"e^{2\pi i\beta}", pos="below left" if beta > 0.5 else "above left", size="footnotesize", gap=3)
        c.caption = rf"$\beta = {beta}$"
