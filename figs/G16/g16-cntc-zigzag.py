"""G16, Chapter 8, fig:cntc-zigzag. A front with many zigzags close to a curve, and one loop.

The loop of radius r runs clockwise in the plane of q and p: q = r sin u, p = r cos u - r. The program asserts that
z' = p q' along the whole curve, that one loop raises z by the area pi r^2, and that the front stays near the line.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R, N, LONG = 0.17, 8, 3.0
u = np.linspace(0, 2 * math.pi, 61)
q, p = R * np.sin(u), R * np.cos(u) - R
z = R**2 * (u / 2 + np.sin(2 * u) / 4 - np.sin(u))
assert np.allclose(p * R * np.cos(u), R**2 * (0.5 + np.cos(2 * u) / 2 - np.cos(u)))   # z' = p q'
assert math.isclose(z[-1], math.pi * R**2)
RISE = N * math.pi * R**2
parts = [np.array([[0.0, 0.0]])]
for k in range(N):
    parts.append(np.stack([(k + 0.5) * LONG / N + q, k * math.pi * R**2 + z], axis=-1))
parts.append(np.array([[LONG, RISE]]))
front = np.concatenate(parts)
assert np.max(np.abs(front[:, 1] - RISE / LONG * front[:, 0])) < 0.12
assert np.max(np.abs(p)) <= 2 * R + 1e-12

ALT = ("Two panels. On the left a dashed line rises slowly from left to right, and a thin zigzag with cusps follows "
       "it. On the right a horizontal line touches the top of a shaded circle. Arrows run to the right on the line "
       "and clockwise on the circle, and dots mark the leftmost and the rightmost point of the circle.")


@figure("g16-cntc-zigzag", size=(5.2, 2.1), panels=2, share=False, ratios=(1.75, 1), alt=ALT)
def draw(a, b):
    a.path([(0, 0), (LONG, RISE)], color="series2", width=1.2, dash="dashed")
    a.path(front, color="series1", width=1.1)
    a.path([(-0.2, -0.28), (0.35, -0.28)], color="muted", width=style.AXIS, arrow="->")
    a.path([(-0.2, -0.28), (-0.2, 0.27)], color="muted", width=style.AXIS, arrow="->")
    a.label((0.35, -0.28), "q", pos="right")
    a.label((-0.2, 0.27), "z", pos="above")
    a.view(-0.3, 3.1, -0.4, 1.0)
    a.caption = "the front"
    c = np.stack([np.sin(u), np.cos(u) - 1], axis=-1)
    b.region(c, color="series3", k=0.82)
    b.path([(-1.5, 0), (1.7, 0)], color="series1", width=1.3, arrow="->")
    b.circle((0, -1), 1, color="series1", width=1.3)
    for m in (0.25, 1.0, 1.75):
        w = np.linspace(m * math.pi - 0.05, m * math.pi + 0.05, 3)
        b.path(np.stack([np.sin(w), np.cos(w) - 1], axis=-1), color="series1", width=1.3, arrow="->")
    for s in (-1, 1):
        b.point((s, -1), color="series2", r=2.3)
    b.label((0, -1), r"\pi r^2", pos="center", color="series3")
    b.path([(-1.7, -2.15), (-0.95, -2.15)], color="muted", width=style.AXIS, arrow="->")
    b.path([(-1.7, -2.15), (-1.7, -1.4)], color="muted", width=style.AXIS, arrow="->")
    b.label((-0.95, -2.15), "q", pos="right")
    b.label((-1.7, -1.4), "p", pos="above")
    b.view(-1.85, 1.8, -2.35, 0.3)
    b.caption = "one loop"
