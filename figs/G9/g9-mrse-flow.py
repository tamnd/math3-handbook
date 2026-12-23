"""G9, Chapter 6, fig:mrse-flow. The slab between the two saddle points of a standing torus, and a Morse chart at a saddle.

(a) The torus ((R + r cos u) sin v, r sin u, (R + r cos u) cos v) seen along its axis. The flow lines are computed for the
gradient of the height with the metric of space, with steps of equal height, for the front half. (b) The chart with
f = c - x^2 + y^2 and the field (-x, y). The flow lines are x y = const. The program checks that the values grow along the lines.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, r = 1.0, 0.42
A, B = -0.4, 0.4
assert -R + r < A < B < R - r


def rate(state):
    """d(u, v)/df along the gradient of the height divided by its square: the height grows with speed 1."""
    u, v = state
    q = R + r * math.cos(u)
    hu, hv = -r * math.sin(u) * math.cos(v), -q * math.sin(v)
    g = np.array([hu / r ** 2, hv / q ** 2])
    return g / (hu * g[0] + hv * g[1])


def height(u, v):
    return (R + r * math.cos(u)) * math.cos(v)


def line(u, side, n=80):
    """The flow line from the level A to the level B through the point with the angle u on the level 0."""
    out = []
    for goal in (A, B):
        x, part = np.array([u, side * math.pi / 2]), []
        dt = goal / n
        for _ in range(n + 1):
            part.append(x)
            k1 = rate(x)
            k2 = rate(x + dt / 2 * k1)
            k3 = rate(x + dt / 2 * k2)
            x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + rate(x + dt * k3))
        out.append(part)
    pts = out[0][::-1] + out[1][1:]
    z = [height(*p) for p in pts]
    assert abs(z[0] - A) < 1e-6 and abs(z[-1] - B) < 1e-6 and all(a < b for a, b in zip(z, z[1:]))
    return np.array([((R + r * math.cos(u)) * math.sin(v), height(u, v)) for u, v in pts])


LINES = [line(math.pi * k / 6, s) for s in (-1, 1) for k in range(1, 6)]


def ends(z):
    """The horizontal extent of the level z on the right side."""
    return math.sqrt((R - r) ** 2 - z * z), math.sqrt((R + r) ** 2 - z * z)


E = 1.0            # the levels a and b are c - E and c + E
ALT = ("Two panels. On the left, a standing torus seen along its axis. Two horizontal lines a and b lie between the lowest and "
       "the highest point of the hole, and cut out a slab of two tubes. Flow lines run up in both tubes from the line a to the "
       "line b. On the right, a chart at a saddle point p. The curves of the level a lie on the left and on the right, those of "
       "the level b above and below. A horizontal segment through p ends on the level a, and a vertical segment through p ends "
       "on the level b. Flow lines come in along the horizontal direction and leave along the vertical one.")


@figure("g9-mrse-flow", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def flow(a, b):
    a.view(-1.95, 1.95, -1.5, 1.5)
    for s in (-1, 1):
        z = np.linspace(A, B, 41)
        inner = [(s * ends(t)[0], t) for t in z]
        outer = [(s * ends(t)[1], t) for t in z]
        a.region(inner + outer[::-1], color="series1", k=0.88)
        for t in (A, B):
            a.segment((s * ends(t)[0], t), (s * ends(t)[1], t), color="ink", width=1.0)
    a.circle((0, 0), R + r, color="ink", width=0.8)
    a.circle((0, 0), R - r, color="ink", width=0.8)
    for p in LINES:
        a.path(p, color="series1", width=0.9)
        a.arrow(p[90], p[100], color="series1", width=0.9)
    for z, pos in ((-R - r, None), (-R + r, None), (R - r, None), (R + r, None)):
        a.point((0, z), color="series2", r=2.0)
    for t, name in ((A, "a"), (B, "b")):
        a.segment((-1.62, t), (-ends(t)[1], t), color="muted", width=0.5, dash="dotted")
        a.label((-1.62, t), name, pos="left", gap=3)

    w = 1.62
    b.view(-w - 0.25, w + 0.25, -w, w)
    t = np.linspace(-w, w, 81)
    side = np.sqrt(E + t * t)
    for s in (-1, 1):
        k = side <= w + 0.05
        b.path(np.stack([s * side[k], t[k]], axis=-1), color="ink", width=1.0)
        b.path(np.stack([t[k], s * side[k]], axis=-1), color="ink", width=1.0)
        for s2 in (-1, 1):
            for c in (0.12, 0.42):
                # x y = c between the levels -E and E: x^2 - y^2 = E at the start and -E at the end
                x0 = math.sqrt((E + math.sqrt(E * E + 4 * c * c)) / 2)
                x = np.geomspace(x0, c / x0, 61)
                assert abs(x[0] ** 2 - (c / x[0]) ** 2 - E) < 1e-9 and abs(x[-1] ** 2 - (c / x[-1]) ** 2 + E) < 1e-9
                p = np.stack([s * x, s2 * c / x], axis=-1)
                b.path(p, color="muted", width=0.7)
                b.arrow(p[17], p[20], color="muted", width=0.7)
    b.segment((-1, 0), (1, 0), color="series2", width=1.9)
    b.segment((0, -1), (0, 1), color="series1", width=1.9)
    b.point((0, 0), color="ink", r=2.2)
    b.label((1, 0), "D_-(p)", pos="right", gap=5, color="series2")
    b.label((0, 1), "D_+(p)", pos="above", gap=5, color="series1")
    b.label((-1, 0), "f = a", pos="left", gap=5)
    b.label((0, -1), "f = b", pos="below", gap=5)
