"""G3, Chapter 9, fig:lgb-polygon.

(a) A closed curve beta in the (u, v) plane with four corners P_1, ..., P_4, run counterclockwise. Each side is the
quadratic Bezier arc from P_i to P_{i+1} with its control point pushed off the chord by BULGE[i] times the chord
length, to the right of the chord (so a positive value makes the side bend outward). Right: its image under the
chart x(u, v) = (u, v, (u^2 - v^2)/4), a curvilinear polygon (def:lgb-curvilinear-polygon) that bounds a simple
region (def:lgb-simple-region). At each corner the arrows are the unit tangents T_i^- (the end of the side before)
and T_i^+ (the start of the side after), and the arc marks the exterior angle theta_i from T_i^- to T_i^+
(def:lgb-exterior-angle).

The method: the program checks that the exterior angles in the plane lie in (-pi, pi), and that the sum of the
turning of the tangent along the smooth sides (from the derivative of the Bezier arcs) and of the exterior angles
is 2 pi, as thm:gpc-hopf-piecewise says for a simple closed curve run counterclockwise.
"""

import math

import numpy as np

from g3kit import Scene, turning
from mhb.figlib import FULL, figure

P = [np.array(p) for p in [(-0.95, -0.75), (0.85, -0.95), (1.05, 0.65), (-0.75, 0.95)]]
BULGE = [0.12, -0.10, 0.15, 0.08]


def control(i):
    a, b = P[i], P[(i + 1) % 4]
    d = b - a
    return (a + b) / 2 + BULGE[i] * np.array([d[1], -d[0]])


def side(i, s):
    a, q, b = P[i], control(i), P[(i + 1) % 4]
    return (1 - s) ** 2 * a + 2 * s * (1 - s) * q + s * s * b


def unit(w):
    return w / np.linalg.norm(w)


T_IN = [unit(P[i] - control((i - 1) % 4)) for i in range(4)]     # T_i^-, the end of the side before P_i
T_OUT = [unit(control(i) - P[i]) for i in range(4)]              # T_i^+, the start of the side after P_i
THETA = [math.atan2(a[0] * b[1] - a[1] * b[0], a @ b) for a, b in zip(T_IN, T_OUT)]
SS = np.linspace(0, 1, 401)
smooth = 0.0
for i in range(4):
    pts = np.array([side(i, s) for s in SS])
    vs = np.diff(pts, axis=0)
    smooth += turning(vs)[:-1].sum()
assert all(abs(t) < math.pi for t in THETA)
assert abs(smooth + sum(THETA) - 2 * math.pi) < 1e-2


def saddle(u, v):
    return np.array([u, v, (u * u - v * v) / 4])


def lift(p):
    return saddle(p[0], p[1])


def push(p, w):
    """The image of the plane vector w at p under the differential of the chart."""
    return np.array([w[0], w[1], (p[0] * w[0] - p[1] * w[1]) / 2])


C = sum(P) / 4
L2, L3 = 0.45, 0.42
ALT = ("Two panels. Left: a four-sided region in the plane with slightly curved sides; at each corner two arrows "
       "show the direction of the side that ends there and of the side that starts there, and a small arc marks "
       "the turn between them. Right: the same region carried onto a saddle-shaped surface, with the same arrows "
       "at its corners.")


@figure("g3-lgb-polygon", size=(FULL, 2.3), panels=2, share=False, ratios=(0.8, 1.2), view=(-70, 42), alt=ALT)
def polygon(a, b):
    a.camera = None
    loop = [side(i, s) for i in range(4) for s in np.linspace(0, 1, 40)]
    a.rounded_rect(-1.35, -1.3, 1.45, 1.3, 0.2, color="muted", dash="dashed")
    a.region(loop, color="accent", edge="ink", width=1.0)
    for i in range(4):
        v = P[i]
        a.arrow(v, v + L2 * T_IN[i], color="ink", width=0.6)
        a.arrow(v, v + L2 * T_OUT[i], color="ink", width=0.6)
        a.angle(v, v + T_IN[i], v + T_OUT[i], r=9, label=rf"\theta_{i + 1}")
        a.point(v)
    a.label(P[0] + L2 * T_IN[0], r"\mathbf{T}_1^-", pos="left", size="footnotesize", halo=True)
    a.label(P[0] + L2 * T_OUT[0], r"\mathbf{T}_1^+", pos="below", size="footnotesize")
    a.label(C, r"\boldsymbol{\beta}", pos="center")
    a.label((1.45, 1.3), r"U", pos="below left")

    s = Scene(b)
    us = np.linspace(-1.4, 1.4, 29)
    sheet = np.array([[saddle(u, v) for v in us] for u in us])
    s.surface(sheet, color="muted", edge="muted", width=0.05, k=(0.5, 0.92))
    n0 = len(s.items)
    for i in range(4):
        fan = np.array([[lift(C + r * (side(i, t) - C)) for t in np.linspace(0, 1, 10)] for r in np.linspace(0, 1, 8)])
        s.surface(fan, color="accent", edge="accent", width=0.02, k=(0.3, 0.6))
    s.items[n0:] = [(d + 0.3, kind, data) for d, kind, data in s.items[n0:]]   # the region lies on the sheet, which has no fold
    s.curve([lift(p) for p in loop] + [lift(loop[0])], bias=0.8, color="ink", width=1.0)
    for i in range(4):
        q = lift(P[i])
        s.arrow(q, q + L3 * unit(push(P[i], T_IN[i])), bias=0.5, color="ink", width=0.6)
        s.arrow(q, q + L3 * unit(push(P[i], T_OUT[i])), bias=0.5, color="ink", width=0.6)
        s.dot(q, r=0.03, bias=0.6)
    s.draw()
    for i in range(4):
        q = lift(P[i])
        b.angle(q, q + push(P[i], T_IN[i]), q + push(P[i], T_OUT[i]), r=9, label=rf"\theta_{i + 1}")
    b.label(lift(C), r"\boldsymbol{\alpha}", pos="center")
