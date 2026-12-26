"""G16, Chapter 2, fig:darb-segments. The proof of Moser's stability theorem as a picture.

A plane stands for the closed forms of one class. The set of the symplectic forms is drawn as the points at a distance
below 0.95 from a half circle, which is the path of the forms. The program asserts that each disc around a point of the
chain lies in this set, that each segment lies in the disc around its first point, and that the segment from the first
to the last form leaves the set.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R, D, r, N = 1.3, 0.95, 0.85, 5
ANG = np.linspace(math.pi, 0, N + 1)
C = R * np.array([np.cos(ANG), np.sin(ANG)]).T


def dist(p):
    """The distance to the half circle of radius R in the upper half plane."""
    p = np.atleast_2d(p)
    up = abs(np.hypot(p[:, 0], p[:, 1]) - R)
    ends = np.minimum(np.hypot(p[:, 0] - R, p[:, 1]), np.hypot(p[:, 0] + R, p[:, 1]))
    return np.where(p[:, 1] >= 0, up, ends)


t = np.linspace(0, 2 * math.pi, 361)
ring = np.array([np.cos(t), np.sin(t)]).T
s = np.linspace(0, 1, 101)[:, None]
for j in range(N):
    assert np.max(dist(C[j] + r * ring)) < D
    assert np.linalg.norm(C[j + 1] - C[j]) < r
assert np.max(dist(C[0] + s * (C[-1] - C[0]))) > D

ALT = ("A rectangle with a shaded set in the form of a wide arch. A curve runs through the arch from a point at the "
       "left end to a point at the right end. Five dashed circles have their centers on the curve, and a chain of five "
       "straight segments joins six points of the curve.")


@figure("g16-darb-segments", size=(4.5, 3.1), alt=ALT)
def segments(c):
    a = np.linspace(0, math.pi, 121)
    outer = (R + D) * np.array([np.cos(a), np.sin(a)]).T
    left = np.array([-R + D * np.cos(a + math.pi), D * np.sin(a + math.pi)]).T
    inner = (R - D) * np.array([np.cos(a[::-1]), np.sin(a[::-1])]).T
    right = np.array([R + D * np.cos(a + math.pi), D * np.sin(a + math.pi)]).T
    c.polygon([(-2.6, -1.15), (2.6, -1.15), (2.6, 2.5), (-2.6, 2.5)], color="muted", width=style.AXIS)
    c.region(np.concatenate([outer, left, inner, right]), color="series3", k=0.86, edge="series3", width=0.8)
    for j in range(N):
        c.circle(C[j], r, color="muted", width=0.6, dash="dashed")
    c.curve(R * np.array([np.cos(a), np.sin(a)]).T, color="series1", width=1.1)
    for j in range(N):
        c.segment(C[j], C[j + 1], color="series2", width=1.3)
    names = [(r"\omega_0", "below"), (r"\omega_{t_1}", "above left"), (r"\omega_{t_2}", "above"), (r"\omega_{t_3}", "above"),
             (r"\omega_{t_4}", "above right"), (r"\omega_1", "below")]
    for p, (n, pos) in zip(C, names):
        c.point(p, n, pos=pos, color="series2", lcolor="ink", halo=True)
