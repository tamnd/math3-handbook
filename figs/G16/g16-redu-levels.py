"""G16, Chapter 6, fig:redu-levels. The reduced spheres of a circle action on CP^2 at four levels, and their area.

At the level t the reduced space is a sphere of area t, drawn with its radius, on one scale.
The program asserts the areas and that the integral of t from 0 to pi is pi^2/2, the volume of CP^2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

LEVELS = np.pi * np.array([0.2, 0.4, 0.6, 0.8])
radius = lambda t: math.sqrt(t / (4 * math.pi))
for t in LEVELS:
    r, h = radius(t), np.linspace(-1, 1, 2001)
    zone = 2 * math.pi * r * np.diff(r * h)
    assert math.isclose(zone.sum(), t)
grid = np.linspace(0, math.pi, 20001)
assert math.isclose(((grid[1:] + grid[:-1]) / 2 * np.diff(grid)).sum(), math.pi**2 / 2)

ALT = ("Two panels. On the left a horizontal axis from 0 to pi with a dot at 0 and four spheres above it that grow from "
       "left to right. On the right the line v = t over the same axis, with a shaded triangle below it up to a value t.")


@figure("g16-redu-levels", size=(5.3, 2.1), panels=2, alt=ALT)
def draw(a, b):
    k = 0.68     # one scale for all four spheres
    a.path([(-0.15, 0), (3.75, 0)], color="ink", width=style.VECTOR, arrow="->")
    for t in LEVELS:
        r = k * radius(t)
        c = np.array([t, 0.35 + r])
        a.circle(c, r, color="series1", width=1.1)
        w = np.linspace(-math.pi / 2, math.pi / 2, 40)
        half = lambda s: c + np.stack([r * np.sin(w), -0.3 * s * r * np.cos(w)], axis=-1)
        a.path(half(1), color="series1", width=style.VECTOR)
        a.path(half(-1), color="series1", width=style.CTRL, dash="dashed")
        a.path([(t, 0.08), (t, 0.29)], color="muted", width=style.CTRL)
        a.segment((t, -0.06), (t, 0.06), color="ink", width=style.VECTOR)
    a.point((0, 0), color="series2", r=2.2)
    a.segment((math.pi, -0.06), (math.pi, 0.06), color="ink", width=style.VECTOR)
    a.label((0, -0.06), "0", pos="below", size="footnotesize")
    a.label((math.pi, -0.06), r"\pi", pos="below", size="footnotesize")
    a.label((LEVELS[2], -0.06), "t", pos="below", size="footnotesize")
    a.label((3.75, 0), r"\mu", pos="above", size="footnotesize")
    a.view(-0.3, 4.0, -0.75, 2.1)
    s = LEVELS[2]
    b.region([(0, 0), (s, 0), (s, s * 0.6)], color="series1", k=0.75)
    b.path([(-0.15, 0), (3.75, 0)], color="ink", width=style.VECTOR, arrow="->")
    b.path([(0, -0.1), (0, 2.05)], color="ink", width=style.VECTOR, arrow="->")
    b.path([(0, 0), (math.pi, 0.6 * math.pi)], color="series1", width=1.4)
    b.path([(s, 0), (s, 0.6 * s)], color="series1", width=style.VECTOR)
    for x, w in ((s, "t"), (math.pi, r"\pi")):
        b.segment((x, -0.06), (x, 0.06), color="ink", width=style.VECTOR)
        b.label((x, -0.06), w, pos="below", size="footnotesize")
    b.label((0, 2.0), "v", pos="right", size="footnotesize")
    b.label((3.75, 0), r"\mu", pos="above", size="footnotesize")
    b.view(-0.3, 4.0, -0.75, 2.1)
    a.caption = "the reduced spaces"
    b.caption = "the density"
