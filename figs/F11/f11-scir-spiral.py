"""F11, Chapter 8, fig:scir-spiral. The universal cover of the circle as a spiral over the circle.

Below is the circle S^1, drawn as an ellipse in an oblique view, with the point base on its right side. Above it
is a helix that turns once around for each floor. The fiber over base is a column of points on a dashed vertical
line, one point for each of the integers -1, 0, 1 and 2. The piece of the helix from 0 to 1 is drawn in the accent
color with an arrow: it is the lift of loop that starts at 0. The program computes the helix as a curve in the
oblique view, checks that it meets the dashed line exactly at the points of the fiber, and draws the back half of
each turn with a dashed line.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.4, 3.0
CX, RX, RY = 2.2, 1.25, 0.28        # the center of the circle in x, and the two radii of the ellipse
Y0, YC, STEP = 1.3, 0.38, 0.42     # the height of floor 0, the height of the circle, the rise for one floor
FLOORS = [-1, 0, 1, 2]
T0, T1 = -1.45, 2.45                # the parameter of the helix runs over these turns


def helix(t):
    """The point of the helix at the parameter t; whole t lie over base."""
    a = 2 * math.pi * t
    return np.array([CX + RX * math.cos(a), Y0 + STEP * t + RY * math.sin(a)])


BASE = np.array([CX + RX, YC])
FIBER = {k: helix(k) for k in FLOORS}
for k, p in FIBER.items():
    assert abs(p[0] - BASE[0]) < 1e-12 and abs(p[1] - (Y0 + STEP * k)) < 1e-12
assert helix(T0)[1] > YC + 0.1 and helix(T1)[1] < H - 0.1


def pieces(t0, t1, n=400):
    """The helix from t0 to t1, cut into front pieces (sin <= 0) and back pieces (sin > 0)."""
    ts = np.linspace(t0, t1, n)
    out, cur, front = [], [], None
    for t in ts:
        f = math.sin(2 * math.pi * t) <= 0
        if front is None or f == front:
            cur.append(helix(t))
        else:
            cur.append(helix(t))
            out.append((front, np.array(cur)))
            cur = [helix(t)]
        front = f
    out.append((front, np.array(cur)))
    return out


ALT = ("An ellipse at the bottom is the circle, with the point base on its right. Above it a spiral turns once "
       "around for each floor. A dashed vertical line rises from base and meets the spiral at four points named "
       "minus 1, 0, 1 and 2. The piece of the spiral from 0 up to 1 is colored, with an arrow: the lift of loop.")


@figure("f11-scir-spiral", size=(W, H), alt=ALT)
def spiral(c):
    c.view(0, W, 0, H)
    th = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([CX + RX * np.cos(th), YC + RY * np.sin(th)], axis=1), color="ink", width=0.9, closed=True)
    for front, pts in pieces(T0, T1):
        c.path(pts, color="ink" if front else "muted", width=0.7, dash="solid" if front else "dashed")
    lift = np.array([helix(t) for t in np.linspace(0, 1, 121)])
    c.curve(lift, width=1.4)
    c.arrow(lift[-12], lift[-1], color="accent", width=1.4)
    c.path([BASE, (BASE[0], helix(2)[1] + 0.3)], color="muted", width=0.4, dash="dashed")
    c.point(BASE, r=1.8)
    c.label(BASE, r"\mathrm{base}", pos="below right", size="footnotesize")
    for k, p in FIBER.items():
        c.point(p, r=1.8)
        c.label(p, str(k), pos="right", size="footnotesize")
    c.label((CX - RX - 0.05, YC), "S^1", pos="left", size="footnotesize")
    c.label((CX - RX - 0.05, Y0 + 0.6 * STEP), r"\mathrm{code}", pos="left", size="footnotesize")
