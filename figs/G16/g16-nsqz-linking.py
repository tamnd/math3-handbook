"""G16, Chapter 10, fig:nsqz-linking. The half ball and the sphere, with one direction for E^- + E^0 and two for E^+.

The program asserts that the circle meets the half disc in exactly one point, and that the circle and the boundary of
the half disc are linked: the circle meets the plane of the half disc once inside the curve and once outside.
"""

import math

import numpy as np

from mhb.figlib import figure

RHO, R = 2.0, 1.0
flat = lambda y, s, u: (y - 0.55 * u, s - 0.42 * u)    # u points toward the reader
t = np.linspace(0, math.pi, 121)
circle = lambda t: (0 * t, R * np.cos(t), R * np.sin(t))
inside = lambda y, s: s > 0 and math.hypot(y, s) < RHO
hits = [(0.0, R), (0.0, -R)]                           # the points of the circle with u = 0
assert [inside(*p) for p in hits] == [True, False]
front, back = np.stack(flat(*circle(t)), axis=-1), np.stack(flat(*circle(-t)), axis=-1)
arc = np.stack([RHO * np.cos(t), RHO * np.sin(t)], axis=-1)

ALT = ("A blue half disc that stands on a horizontal axis. An orange closed curve passes through it in one point, marked "
       "with a dot, on the vertical axis labeled e. The curve goes below the lower edge of the half disc. Its part "
       "behind the half disc is dashed.")


@figure("g16-nsqz-linking", size=(4.4, 2.8), alt=ALT)
def draw(c):
    hidden = np.array([inside(*p) for p in back])
    c.path(back[~hidden], color="series2", width=1.5)
    c.region(np.concatenate([arc, [(-RHO, 0)]]), color="series1", k=0.82)
    c.arrow((0, -1.5), (0, 2.6), color="muted", width=0.5, label="e", pos="right")
    c.arrow((-2.7, 0), (2.8, 0), color="muted", width=0.5, label=r"E^- \oplus E^0", pos="below")
    c.path(np.concatenate([arc, [arc[0]]]), color="series1", width=1.4)
    c.path(back[hidden], color="series2", width=1.1, dash="dashed")
    c.path(front, color="series2", width=1.5)
    c.point((0, R), color="ink", r=2.4)
    c.label((1.0, 1.0), r"\Sigma", pos="center", color="series1")
    c.label(front[70], r"\Gamma", pos="left", color="series2")
    c.view(-2.9, 3.6, -1.6, 2.8)
