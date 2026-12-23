"""G9, Chapter 5, fig:tubn-corner. The map q that doubles the angles at a corner.

q(s, t) = (s^2 - t^2, 2 s t)/sqrt(s^2 + t^2). (a) The quadrant with the rays of the angles 0, 15, ..., 90 degrees and four arcs.
(b) The images. The program checks that q doubles the angles, keeps the distances to the corner, and maps the two sides to
the two halves of the line.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def q(p):
    s, t = p[..., 0], p[..., 1]
    r = np.hypot(s, t)
    return np.stack([(s * s - t * t) / r, 2 * s * t / r], axis=-1)


ANGLES = np.radians(np.arange(0, 91, 15))
for x in ANGLES:
    p = 0.7 * np.array([math.cos(x), math.sin(x)])
    assert np.allclose(q(p), 0.7 * np.array([math.cos(2 * x), math.sin(2 * x)]), atol=1e-12)
RADII = (0.25, 0.5, 0.75, 1.0)
FINE = np.radians(np.linspace(0, 90, 61))

ALT = ("Two panels. On the left, a quarter of a disc with seven rays from the corner and four arcs around it. On the right, half a "
       "disc with the images of the same rays and arcs. The two straight sides of the quarter form one straight line now.")


@figure("g9-tubn-corner", size=(FULL * 0.8, 1.6), panels=2, share=False, ratios=(1.0, 1.7), alt=ALT)
def corner(a, b):
    ident = lambda p: p
    a.view(-0.24, 1.2, -0.16, 1.12)
    b.view(-1.2, 1.2, -0.16, 1.12)
    for ax, f in ((a, ident), (b, q)):
        arc = np.stack([np.cos(FINE), np.sin(FINE)], axis=1)
        ax.path(np.concatenate([[(0, 0)], f(arc)]), color=None, closed=True, fill=tint("muted", 0.88))
        for r in RADII:
            ax.path(f(r * arc), color="muted", width=0.6)
        for x in ANGLES[1:-1]:
            ax.segment((0, 0), f(np.array([math.cos(x), math.sin(x)])), color="muted", width=0.6)
        ax.segment((0, 0), f(np.array([1.08, 0.0])), color="series1", width=1.6)
        ax.segment((0, 0), f(np.array([0.0, 1.08])), color="series2", width=1.6)
        ax.point((0, 0), color="ink", r=2.0)
