"""P8, Chapter 8, fig:gcp-escape. A line through the centre of the sphere that misses a closed set.

The set consists of two caps of the unit sphere of R^3 and an arc between them. The program looks at the sphere from a
fixed direction, checks that the parts of the set are on the visible side, and that the line has an angle of more than 10
degrees to each point of the set and to its opposite.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EYE = np.array([1.0, -0.35, 0.45])
EYE /= np.linalg.norm(EYE)
RIGHT = np.cross([0, 0, 1], EYE)
RIGHT /= np.linalg.norm(RIGHT)
UP = np.cross(EYE, RIGHT)


def flat(p):
    return float(p @ RIGHT), float(p @ UP)


def point(x, y):
    """The visible point of the sphere over the point (x, y) of the picture."""
    return x * RIGHT + y * UP + math.sqrt(1 - x * x - y * y) * EYE


def cap(centre, angle):
    n = point(*centre)
    u = np.cross(n, RIGHT + 0.3 * UP)
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    t = np.linspace(0, 2 * math.pi, 73)
    return [math.cos(angle) * n + math.sin(angle) * (math.cos(s) * u + math.sin(s) * v) for s in t]


ONE, TWO = cap((-0.42, 0.3), 0.3), cap((0.35, 0.5), 0.2)
ARC = [point(x, 0.36 + 0.1 * (x + 0.42)) for x in np.linspace(-0.135, 0.185, 21)]
LINE = point(-0.6, -0.2)
for p in ONE + TWO + ARC:
    assert p @ EYE > 0 and math.isclose(np.linalg.norm(p), 1)
    assert abs(p @ LINE) < math.cos(math.radians(10))

ALT = ("A sphere with its equator. Two shaded caps joined by an arc lie on the upper front side. A straight line through "
       "the centre leaves the sphere at the lower left on the front and at the right on the back, below the caps.")


@figure("p8-gcp-escape", size=(0.55 * FULL, 2.1), alt=ALT)
def escape(c):
    c.circle((0, 0), 1, color="ink", width=1.0)
    ring = [np.array([math.cos(t), math.sin(t), 0]) for t in np.linspace(0, 2 * math.pi, 181)]
    front = sorted((p for p in ring if p @ EYE >= 0), key=lambda p: p @ RIGHT)
    back = sorted((p for p in ring if p @ EYE < 0), key=lambda p: p @ RIGHT)
    c.curve([flat(p) for p in front], color="muted", width=0.6)
    c.curve([flat(p) for p in back], color="muted", width=0.6, dash="dotted")
    for part in (ONE, TWO):
        c.region([flat(p) for p in part], color="accent")
        c.curve([flat(p) for p in part], color="accent", width=1.0)
    c.curve([flat(p) for p in ARC], color="accent", width=1.2)
    x, y = flat(LINE)
    c.segment((x, y), (2.1 * x, 2.1 * y), color="ink", width=1.0)
    c.segment((x, y), (-x / math.hypot(x, y), -y / math.hypot(x, y)), color="ink", width=0.8, dash="dashed")
    c.segment((-x / math.hypot(x, y), -y / math.hypot(x, y)), (-2.1 * x, -2.1 * y), color="ink", width=1.0)
    c.point((x, y), color="ink", r=1.8)
    c.point((0, 0), "0", pos="below", color="ink", r=1.4)
    c.label(flat(point(-0.42, 0.3)), "T")
