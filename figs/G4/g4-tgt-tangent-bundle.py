"""G4, Chapter 2, fig:tgt-tangent-bundle.

Two panels. (a) The unit circle in the plane with its tangent lines at the twelve points of angle 2 pi k / 12, each
with the vector d/dtheta = (-sin theta, cos theta) at its point. (b) The cylinder S^1 x R, which is TS^1 under the
map (p, t d/dtheta) -> (p, t), with the twelve fibres drawn upright and the vector field X = f d/dtheta for
f(theta) = 0.3 + 0.6 sin(2 theta), drawn as the curve theta -> (cos theta, sin theta, f(theta)) on the cylinder.

The program checks that each d/dtheta is a unit vector orthogonal to its point, that the tangent lines at two
neighbouring points meet (so the lines in (a) cross), and that the curve stays on the cylinder within the drawn
heights.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure

N = 12
TH = [2 * math.pi * k / N for k in range(N)]
H = 1.25


def dtheta(t):
    return np.array([-math.sin(t), math.cos(t)])


def f(t):
    return 0.3 + 0.6 * math.sin(2 * t)


for t in TH:
    p = np.array([math.cos(t), math.sin(t)])
    assert abs(np.linalg.norm(dtheta(t)) - 1) < 1e-12 and abs(p @ dtheta(t)) < 1e-12
# the tangent lines at angles 0 and 2 pi / 12 meet at the point (1, tan(pi / 12)), inside the drawn segments
q = np.array([1, math.tan(math.pi / N)])
assert abs(q[1]) < 1.1 and abs(q @ np.array([math.cos(TH[1]), math.sin(TH[1])]) - 1) < 1e-12
assert max(abs(f(t)) for t in np.linspace(0, 2 * math.pi, 361)) < H

C = grid(lambda u, v: np.array([math.cos(u), math.sin(u), v]), 0, 2 * math.pi, -H, H, 36, 4)
ALT = ("Two panels. On the left, a circle in the plane with twelve tangent lines, one at each of twelve equally "
       "spaced points, and a short arrow along each line; the lines cross each other. On the right, an upright "
       "cylinder with twelve vertical lines on it, one above each point, and a wavy closed curve around the "
       "cylinder.")


@figure("g4-tgt-tangent-bundle", size=(FULL, 2.6), panels=2, view=(-55, 22), share=False, alt=ALT)
def tangent_bundle(a, b):
    a.circle((0, 0), 1, color="ink", width=0.8)
    for t in TH:
        p = np.array([math.cos(t), math.sin(t)])
        a.segment(p - 1.1 * dtheta(t), p + 1.1 * dtheta(t), color="muted", width=0.4)
        a.arrow(p, p + 0.45 * dtheta(t), color="series1", width=0.9)
        a.point(p)
    a.label((0, 0), "S^1", pos="center")
    a.label((math.cos(TH[1]), math.sin(TH[1])) + 0.45 * dtheta(TH[1]), r"\partial_\theta", pos="above right",
            color="series1", size="footnotesize", halo=True)
    s = Scene(b)
    s.surface(C, color="series4", edge="series4", width=0.05, k=(0.35, 0.85), opacity=0.55)
    for t in TH:
        s.curve([(math.cos(t), math.sin(t), -H), (math.cos(t), math.sin(t), H)], color="muted", width=0.5)
    s.curve([(math.cos(t), math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 181)], color="ink", width=0.7)
    s.curve([(math.cos(t), math.sin(t), f(t)) for t in np.linspace(0, 2 * math.pi, 181)], color="series1",
            width=1.0)
    s.draw()
    b.label((1.0, 0, H), r"T_pS^1", pos="above", size="footnotesize")
    b.label((math.cos(-1.9), math.sin(-1.9), -H), r"S^1 \times \mathbb{R}", pos="below")
    b.label((math.cos(-0.6), math.sin(-0.6), f(-0.6)), "X", pos="right", color="series1", halo=True)
