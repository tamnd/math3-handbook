"""G5, Chapter 4, fig:covr-evenly-covered. An evenly covered open set and its three sheets.

The base X is drawn as the ellipse with centre (0, 0) and half axes 2.6 and 0.75, and the open set U is the ellipse
with centre (0, 0) and half axes 1.1 and 0.35. Above it the sheets V_1, V_2, V_3 are the copies of U moved up by
h = 1.5, 2.4 and 3.3, and on the sheet moved up by h the map p is (x, y) -> (x, y - h). The point
x = (0.35, 0.05) of U has the preimage x + (0, 1.5 + 0.9 (i - 1)) in V_i. The program checks that the three sheets are
disjoint, that the projection maps each sheet onto U, that U lies inside X, and that each preimage of x lies in its
sheet.
"""

import numpy as np

from mhb.figlib import WIDE, figure

AX, AY = 1.1, 0.35          # half axes of U
BX, BY = 2.6, 0.75          # half axes of X
LIFT = (1.5, 2.4, 3.3)      # heights of the sheets
XP = np.array([0.35, 0.05])


def ellipse(cx, cy, a, b, n=120):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)


def inside(q, cy, a=AX, b=AY):
    return (q[0] / a) ** 2 + ((q[1] - cy) / b) ** 2 < 1


for h1, h2 in zip(LIFT, LIFT[1:]):
    assert h1 + AY < h2 - AY                       # disjoint sheets
for q in ellipse(0, 0, AX, AY):
    assert inside(0.999 * q, 0, BX, BY)            # U inside X
assert inside(XP, 0)
for h in LIFT:
    assert inside(XP + np.array([0, h]), h)
    assert np.allclose(ellipse(0, h, AX, AY) - np.array([0, h]), ellipse(0, 0, AX, AY))

ALT = ("At the bottom a wide flat oval X with a small shaded oval U inside it. Above U three shaded ovals of the same "
       "size, V_1, V_2 and V_3, one above the other. Arrows marked p go down from each of them to U. A point x in U "
       "and one point above it in each of the three ovals are joined by a dashed vertical line.")


@figure("g5-covr-evenly-covered", size=(WIDE * 0.8, 2.6), alt=ALT)
def plot(c):
    c.region(ellipse(0, 0, BX, BY), color="muted", k=0.9, edge="ink", width=0.7)
    c.region(ellipse(0, 0, AX, AY), color="accent", k=0.7, edge="accent", width=1.0)
    for i, h in enumerate(LIFT):
        c.region(ellipse(0, h, AX, AY), color="accent", k=0.7, edge="accent", width=1.0)
        c.label((-AX, h), f"V_{i + 1}", pos="left")
        c.point(XP + np.array([0, h]), r=1.5)
        th = np.radians((60, 35, 10)[i])
        end = np.array([AX * np.cos(th), AY * np.sin(th)]) + 0.06 * np.array([np.cos(th), np.sin(th)])
        start = np.array([AX + 0.05, h])
        ctrl = np.array([AX + 0.45 + 0.35 * i, (h + end[1]) / 2])
        s = np.linspace(0, 1, 30)[:, None]
        c.path((1 - s) ** 2 * start + 2 * s * (1 - s) * ctrl + s ** 2 * end, color="muted", width=0.6, arrow="->")
    c.segment(XP, XP + np.array([0, LIFT[-1]]), color="muted", width=0.4, dash="dashed")
    c.point(XP, "x", pos="below right", r=1.5)
    c.label((-0.55, -0.02), "U", pos="center", color="accent")
    c.label((BX, 0), "X", pos="right")
    c.label((AX + 0.63, 1.68), "p", pos="right")
