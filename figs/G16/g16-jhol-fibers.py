"""G16, Chapter 9, fig:jhol-fibers. The product of a sphere with a torus, and the spheres over five points.

The program asserts that the five points are in the parallelogram and that the drawn spheres do not meet.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure

E1, E2 = np.array([5.0, 0.0]), np.array([1.5, 1.1])
POINTS = [(0.1, 0.45), (0.3, 0.45), (0.5, 0.45), (0.7, 0.45), (0.9, 0.45)]
R, UP = 0.44, np.array([0.0, 1.75])
base = [s * E1 + t * E2 for s, t in POINTS]
centers = [p + UP for p in base]
assert all(0 < s < 1 and 0 < t < 1 for s, t in POINTS)
assert all(math.dist(p, q) > 2 * R + 0.05 for p, q in itertools.combinations(centers, 2))

ALT = ("A row of five equal blue spheres above a gray parallelogram. A dashed line goes down from each sphere to a "
       "point of the parallelogram. The horizontal sides carry one arrow each, and the slanted sides carry two arrows "
       "each. The point c, the parallelogram T and one sphere have names.")


@figure("g16-jhol-fibers", size=(4.5, 2.4), alt=ALT)
def draw(c):
    quad = [np.zeros(2), E1, E1 + E2, E2]
    c.region(quad, color="ink", k=0.92, edge="ink", width=0.8)
    for o in (np.zeros(2), E2):
        c.path([o + 0.47 * E1, o + 0.53 * E1], color="ink", width=0.8, arrow="->")
    for o in (np.zeros(2), E1):
        for f in (0.5, 0.62):
            c.path([o + (f - 0.06) * E2, o + f * E2], color="ink", width=0.8, arrow="->")
    t = np.linspace(0, math.pi, 40)
    for p, q in zip(base, centers):
        c.path([p, q - (0, R)], color="muted", width=0.6, dash="dashed")
        c.point(p, color="series2", r=2.2)
        c.region(q + R * np.stack([np.cos(2 * t), np.sin(2 * t)], axis=-1), color="series1", k=0.82)
        c.circle(q, R, color="series1", width=1.1)
        c.path(q + np.stack([-R * np.cos(t), -0.26 * R * np.sin(t)], axis=-1), color="series1", width=0.7)
        c.path(q + np.stack([R * np.cos(t), 0.26 * R * np.sin(t)], axis=-1), color="series1", width=0.5,
               dash="dashed")
    c.label(base[0], "c", pos="right", color="series2", gap=4)
    c.label(centers[0] + (0, R), r"S^2 \times \{c\}", pos="above", color="series1")
    c.label(E1 + 0.1 * E2, "T", pos="right", gap=5)
    c.view(-0.15, 6.7, -0.2, 3.2)
