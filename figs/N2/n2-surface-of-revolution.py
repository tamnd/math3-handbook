"""N2, Chapter 14, fig:surf-revolution.

A surface of revolution. The left panel is the profile curve (g(t), h(t)) in the xz-plane, with g(t) = 1 + 0.4 sin(2t)
and h(t) = t for 0 <= t <= 3, and the distance g(2) from the axis at the height h(2) = 2. The right panel is the
surface r(t, theta) = (g(t) cos theta, g(t) sin theta, h(t)) that the curve sweeps out when it turns around the
z-axis, with the circle t = 2 in colour.

The method: the program cuts the rectangle [0, 3] x [0, 2 pi] into small cells and draws them from back to front (a
cell that the later cells cover completely is left out), the inner side darker than the outer side, since the open
top shows a part of the inner side. It draws the rim at the top and the front half of the circle t = 2 last. It
checks that g > 0 on [0, 3], so that the surface does not meet the axis, and that the points of the circle t = 2
have the distance g(2) from the axis and the height 2.
"""

import math

import numpy as np

from _surf import hidden
from mhb.figlib import FULL, figure, tint

T0, T1, TC = 0.0, 3.0, 2.0
VIEW = (-40, 18)


def g(t):
    return 1 + 0.4 * math.sin(2 * t)


def r(t, th):
    return np.array([g(t) * math.cos(th), g(t) * math.sin(th), t])


def outer(t, th):
    n = np.array([math.cos(th), math.sin(th), -0.8 * math.cos(2 * t)])
    return n / np.linalg.norm(n)


TS = np.linspace(T0, T1, 301)
assert min(g(t) for t in TS) > 0.5
CIRCLE = [r(TC, th) for th in np.linspace(0, 2 * math.pi, 121)]
assert all(abs(math.hypot(p[0], p[1]) - g(TC)) < 1e-12 and abs(p[2] - TC) < 1e-12 for p in CIRCLE)
ALT = ("Two panels. On the left, a wavy curve in the plane with the axes x and z, between the heights 0 and 3, "
       "always to the right of the z-axis; a horizontal segment at the height 2 joins the axis to the curve. On the "
       "right, the vase-shaped surface that the curve sweeps out when it turns around the z-axis, with a horizontal "
       "circle in colour at the height 2.")


@figure("n2-surface-of-revolution", size=(FULL, 2.6), panels=2, view=VIEW, share=False, ratios=(0.8, 1.2), alt=ALT)
def revolution(left, right):
    left.axes(0, 1.8, 0, 3.4, xlabel="x", ylabel="z", xticks=[1], yticks=[1, 2, 3])
    left.path([(g(t), t) for t in TS], color="accent", width=1.0)
    left.segment((0, TC), (g(TC), TC), color="ink", width=0.7)
    left.point((g(TC), TC))
    left.label((g(TC) / 2, TC), r"g(2)", pos="above")
    left.label((g(0.8), 0.8), r"(g(t), h(t))", pos="right")
    cam = right.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    quads = []
    nt, nth = 27, 48
    for i in range(nt):
        for j in range(nth):
            t0, t1 = T0 + (T1 - T0) * i / nt, T0 + (T1 - T0) * (i + 1) / nt
            a0, a1 = 2 * math.pi * j / nth, 2 * math.pi * (j + 1) / nth
            pts = [r(t0, a0), r(t1, a0), r(t1, a1), r(t0, a1)]
            n = outer((t0 + t1) / 2, (a0 + a1) / 2)
            if n @ cam.eye > 0:
                k = 0.6 + 0.32 * max(0.0, float(n @ light))
            else:
                k = 0.45 + 0.25 * max(0.0, float(-n @ light))
            quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    flat = [cam.project(np.array(pts)) for _, pts, _ in quads]
    covered = hidden(flat)
    for n, (_, pts, k) in enumerate(quads):
        if n not in covered:
            right.path(flat[n], color=tint("accent", k - 0.06), width=0.15, closed=True, fill=tint("accent", k))
    run = []
    for p, q in zip(CIRCLE, CIRCLE[1:]):
        if outer(TC, math.atan2(p[1], p[0])) @ cam.eye > 0:
            run = run or [p]
            run.append(q)
        elif run:
            right.path(run, color="accent", width=1.0)
            run = []
    if run:
        right.path(run, color="accent", width=1.0)
    right.path([r(T1, th) for th in np.linspace(0, 2 * math.pi, 121)], color="accent", width=0.4)
    right.arrow3((0, 0, T1), (0, 0, T1 + 0.9), color="muted", width=0.5, label="z", pos="above")
    right.label(r(TC, math.radians(-40)), r"t = 2", pos="below left")
