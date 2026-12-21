"""G3, Chapter 10, fig:ggb-sphere-field.

The field w = y_s of ex:ggb-sphere-field on the unit sphere, where y(s, t) = (2s, 2t, s^2 + t^2 - 1)/(1 + s^2 + t^2)
is the stereographic chart from the north pole n. Its flow lines are the images of the lines t = c, circles through n,
all tangent there to the x-axis. Left: the sphere from the side with seven flow lines and arrows of w on them. Right:
the field near n in the chart x from the south pole, where it is -(u^2 - v^2, 2uv) times a positive factor, as short
arrows of one length, with the flow lines, the circles through 0 tangent to the u-axis.

The method: the program checks at sample points that y_s equals (v^2 - u^2) x_u - 2uv x_v, with (u, v) = (s, t)/(s^2 +
t^2), and that the field of the right panel turns twice on a circle around 0.
"""

import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure


def x(u, v):
    q = 1 + u * u + v * v
    return np.array([2 * u, 2 * v, 1 - u * u - v * v]) / q


def y(s, t):
    q = 1 + s * s + t * t
    return np.array([2 * s, 2 * t, s * s + t * t - 1]) / q


def y_s(s, t, h=1e-6):
    return (y(s + h, t) - y(s - h, t)) / (2 * h)


for s, t in ((0.7, 0.3), (-1.2, 2.0), (3.0, -0.4)):
    r2 = s * s + t * t
    u, v = s / r2, t / r2
    h = 1e-6
    xu = (x(u + h, v) - x(u - h, v)) / (2 * h)
    xv = (x(u, v + h) - x(u, v - h)) / (2 * h)
    assert np.allclose(y(s, t), x(u, v))
    assert np.allclose(y_s(s, t), (v * v - u * u) * xu - 2 * u * v * xv, atol=1e-6)


def chart(u, v):
    return np.array([-(u * u - v * v), -2 * u * v])


turn = 0.0
prev = math.atan2(*reversed(chart(0.5, 0.0)))
for i in range(1, 721):
    a = 2 * math.pi * i / 720
    cur = math.atan2(*reversed(chart(0.5 * math.cos(a), 0.5 * math.sin(a))))
    turn += (cur - prev + math.pi) % (2 * math.pi) - math.pi
    prev = cur
assert round(turn / (2 * math.pi)) == 2

CS = (-2.5, -1.0, -0.4, 0.0, 0.4, 1.0, 2.5)
ALT = ("Left: a shaded sphere seen from the side, with seven circles on it that all pass through the north pole n "
       "and touch each other there; arrows on the circles show the direction of the field. Right: a square chart around "
       "a dot n with short grey arrows and circles through n that touch the horizontal axis there; the arrows follow "
       "the circles and turn twice as a point goes once around n.")


@figure("g3-ggb-sphere-field", size=(FULL * 0.9, 2.3), panels=2, ratios=(1.0, 1.0), view=(-62, 28), share=False, alt=ALT)
def sphere_field(a, b):
    s = Scene(a)
    th = np.linspace(0, math.pi, 25)
    ph = np.linspace(0, 2 * math.pi, 49)
    P = np.array([[[math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)] for p in ph] for t in th])
    s.surface(P, color="accent", edge="light", width=0.03, k=(0.8, 0.97))
    T = np.tan(np.linspace(-math.pi / 2 + 0.01, math.pi / 2 - 0.01, 241))
    for c in CS:
        s.curve([y(t * (1 + abs(c)), c) for t in T], color="accent", width=0.8, bias=0.08)
        for s0 in (-1.2 * (1 + abs(c)), 0.0, 1.2 * (1 + abs(c))):
            p = y(s0, c)
            d = y_s(s0, c)
            if p @ a.camera.eye < 0.15:
                continue
            s.arrow(p, p + 0.22 * d / np.linalg.norm(d), color="ink", width=0.7, bias=0.04)
    n = np.array([0.0, 0.0, 1.0])
    s.dot(n, r=0.035, bias=0.1)
    s.draw()
    a.label(n, r"\mathbf{n}", pos="above")

    b.camera = None
    for u in np.linspace(-1, 1, 9):
        for v in np.linspace(-1, 1, 9):
            if math.hypot(u, v) < 0.1:
                continue
            d = chart(u, v)
            d = d / np.linalg.norm(d)
            b.arrow((u - 0.09 * d[0], v - 0.09 * d[1]), (u + 0.09 * d[0], v + 0.09 * d[1]), color="muted", width=0.45)
    b.segment((-1.1, 0), (1.1, 0), color="accent", width=0.8)
    for c in CS:
        if c == 0:
            continue
        r = 1 / (2 * abs(c))
        cy = 1 / (2 * c)
        pts = [(r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)]
        run = []
        for p in pts + [(9, 9)]:
            if max(abs(p[0]), abs(p[1])) <= 1.1:
                run.append(p)
            else:
                if len(run) > 1:
                    b.path(run, color="accent", width=0.8)
                run = []
    b.point((0, 0), label=r"\mathbf{n}", pos="below right", halo=True)
    b.label((1.1, 0), "u", pos="right")
    b.label((0, 1.1), "v", pos="above")
