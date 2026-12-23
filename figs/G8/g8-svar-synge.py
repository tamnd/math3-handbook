"""G8, Chapter 7, fig:svar-synge.

(a) The spheroid with the half axes 1, 1 and C = 0.6, its equator, and the loops exp(sE) for s = -0.4, -0.2, 0.2 and 0.4: the parallels at
the arc length |s| from the equator. Hidden parts are thin and dashed. (b) The length 2 pi cos(u(s)) of the loops, where the point
(cos u, C sin u) of the meridian has the arc length s from the equator, and the parabola 2 pi - pi K s^2 with K = 1/C^2.

The program solves u' = (sin^2 u + C^2 cos^2 u)^(-1/2) with the method of Runge and Kutta, 2000 steps, and checks the numbers 6.283, 5.957,
5.153 and 17.45.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from g8rcurkit import Plot
from g8svarkit import draw_curve
from mhb.figlib import FULL, figure

C, K = 0.6, 1 / 0.36


def angle(s, n=2000):
    g = lambda u: 1 / math.sqrt(math.sin(u) ** 2 + (C * math.cos(u)) ** 2)
    u, h = 0.0, s / n
    for _ in range(n):
        k1 = g(u)
        k2 = g(u + h / 2 * k1)
        k3 = g(u + h / 2 * k2)
        k4 = g(u + h * k3)
        u += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return u


def length(s):
    return 2 * math.pi * math.cos(angle(s))


assert [f"{length(s):.3f}" for s in (0, 0.2, 0.4)] == ["6.283", "5.957", "5.153"]
assert f"{2 * math.pi * K:.2f}" == "17.45" and abs((length(1e-2) - 2 * math.pi) / 1e-4 + math.pi * K) < 1e-2
COLORS = {0.0: "ink", 0.2: "series1", 0.4: "series2"}
ALT = ("On the left a flat spheroid with its equator and two parallels on each side of it. On the right a curve with its top at 6.283 "
       "in the middle, with points on both sides, and a dashed parabola that falls faster.")


@figure("g8-svar-synge", size=(FULL, 2.3), panels=2, ratios=(1.15, 1.0), share=False, view=(0, 16), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(lambda u, t: np.array([math.sin(u) * math.cos(t), math.sin(u) * math.sin(t), C * math.cos(u)]), 0, math.pi, 0, 2 * math.pi, 18, 36),
              color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    eye = np.array(s.cam.eye)
    for v in (-0.4, -0.2, 0.0, 0.2, 0.4):
        u, color = angle(v), COLORS[abs(v)]
        ring = [(math.cos(u) * math.cos(t), math.cos(u) * math.sin(t), C * math.sin(u)) for t in np.linspace(-math.pi, math.pi, 181)]
        draw_curve(a, ring, eye, w=(1, 1, 1 / C ** 2), color=color, width=1.7 if v == 0 else 1.2)
    p = Plot(b, (-0.56, 0.56), (4.2, 6.6), xlabel="s", ylabel="L", W=2.8, H=2.2, xticks=[(x, f"{x}") for x in (-0.4, -0.2, 0.2, 0.4)],
             yticks=[(5, "5"), (6, "6")])
    p.f(lambda x: 2 * math.pi - math.pi * K * x * x, -0.48, 0.48, color="muted", width=0.9, dash="dashed")
    p.f(length, -0.52, 0.52, n=52, color="ink", width=1.2)
    for v in (-0.4, -0.2, 0.0, 0.2, 0.4):
        p.dot((v, length(v)), r=1.8, color=COLORS[abs(v)])
    p.label((0, length(0)), "6.283", pos="above", gap=3)
    p.label((0.2, length(0.2)), "5.957", pos="above right", color="series1", gap=2)
    p.label((0.4, length(0.4)), "5.153", pos="above right", color="series2", gap=2)
