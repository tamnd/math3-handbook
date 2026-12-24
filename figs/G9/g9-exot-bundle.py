"""G9, Chapter 10, fig:exot-bundle. Two halves of a sphere bundle and the gluing over the common boundary.

Each half is drawn as a cylinder, an interval times a circle. Four points on the left end go to points on the right end that are
turned by the angle TURN. The program checks that the gluing maps the circle to the circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R, FLAT, TURN = 0.62, 0.3, math.radians(25)
T = np.linspace(-math.pi / 2, math.pi / 2, 41)


def point(x, t):
    """The point of the fibre circle over x with the angle t. It lies in front for cos t > 0."""
    return np.stack([x + FLAT * R * np.cos(t), R * np.sin(t)], axis=-1)


t = np.linspace(0, 2 * math.pi, 9)
assert np.allclose(np.hypot((point(0, t + TURN)[:, 0]) / FLAT, point(0, t + TURN)[:, 1]), R)

ALT = ("Two horizontal cylinders with a gap between them. Each one stands over a line segment, and one circle in the middle of each is marked. "
       "Four arrows cross the gap from points on the right end of the first cylinder to points on the left end of the second one, which lie "
       "higher.")


@figure("g9-exot-bundle", size=(FULL, 2.3), alt=ALT)
def bundle(ax):
    ax.view(-3.7, 3.7, -1.75, 1.35)
    for x0, x1, colour, mark in ((-3.0, -1.0, "series1", -2.0), (1.0, 3.0, "series2", 2.0)):
        body = np.concatenate([point(x0, T + math.pi), point(x1, T)])
        ax.path(body, color=None, closed=True, fill=tint(colour, 0.84))
        for s in (-1, 1):
            ax.segment((x0, s * R), (x1, s * R), width=1.0)
        for x, c, w in ((x0, "ink", 0.9), (x1, "ink", 0.9), (mark, colour, 1.4)):
            ax.path(point(x, T), color=c, width=w)
            ax.path(point(x, T + math.pi), color=c, width=w * 0.7, dash="solid" if x == x0 else "dashed")
        ax.segment((x0, -1.2), (x1, -1.2), color=colour, width=1.6)
        ax.point((mark, -1.2), color=colour)
        ax.segment((mark, -1.12), (mark, -0.72), color="muted", width=0.6, dash="dashed")
        ax.label((mark + FLAT * R, 0), "S^3", pos="right", color=colour, gap=3)
        ax.label((x0 if x0 < 0 else x1, -1.2), "D^4", pos="left" if x0 < 0 else "right", color=colour, gap=4)
        ax.label((mark, -1.2), "u" if x0 < 0 else "u'", pos="below", color=colour, gap=4)
    for a in np.radians([-60, -20, 20, 60]):
        p, q = point(-1.0, a), point(1.0, a + TURN)
        d = q - p
        ax.path([p + 0.05 * d, p + 0.94 * d], color="series3", width=0.8, arrow="->")
        ax.point(p, color="series3", r=1.4)
        ax.point(q, color="series3", r=1.4)
    ax.label((0, 0.82), r"v \mapsto u^h v u^j", pos="center", color="series3")
    ax.point((-1.0, -1.2), color="ink", r=1.4)
    ax.point((1.0, -1.2), color="ink", r=1.4)
    ax.path([(-0.9, -1.2), (0.9, -1.2)], color="muted", width=0.7, dash="dashed")
    ax.label((0, -1.2), "|u| = 1", pos="below", size="footnotesize", gap=4)
