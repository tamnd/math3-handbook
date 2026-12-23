"""G12, Chapter 1, fig:gliea-semidirect.

(a) The motions (b, R) and (b', R') of the plane, as the images of a flag at 0. (b) Their product: first (b', R'), then
(b, R). Its flag stands at b + R b' and is turned by R R'.

The program checks the product rule on the points of the flag.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def turn(deg):
    t = math.radians(deg)
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


B, R = np.array([2.3, 0.7]), turn(35)
B2, R2 = np.array([1.5, -0.6]), turn(-70)
FLAG = np.array([(0, 0), (0, 0.95), (0.55, 0.75), (0, 0.55)])
for p in FLAG:
    assert np.allclose(R @ (R2 @ p + B2) + B, (R @ R2) @ p + (B + R @ B2))
END = B + R @ B2
ALT = ("On the left a dashed flag at the origin and two solid flags, one at the tip of the arrow b, turned to the left, "
       "and one at the tip of the arrow b prime, turned to the right. On the right the arrow b, then the arrow R b prime, "
       "and a flag at its tip.")


def flag(ax, m, b, first=False):
    p = [m @ q + b for q in FLAG]
    if first:
        ax.path(p[:2], color="muted", width=0.8, dash="dashed")
        ax.path(p[1:], color="muted", width=0.6, dash="dashed")
        return
    ax.path(p[1:], color="accent", width=0.8, closed=True, fill=tint("accent", 0.7))
    ax.path(p[:2], color="accent", width=1.4)


@figure("g12-gliea-semidirect", size=(FULL, 2.1), panels=2, ratios=(1.0, 1.2), alt=ALT)
def semidirect(l, r):
    o = np.zeros(2)
    for ax in (l, r):
        flag(ax, np.eye(2), o, True)
        ax.arrow(o, B, color="ink", width=0.8)
        ax.point(o, "0", pos="left")
    flag(l, R, B)
    flag(l, R2, B2)
    l.arrow(o, B2, color="ink", width=0.8)
    l.label(0.55 * B, "b", pos="above", gap=4)
    l.label(0.5 * B2, "b'", pos="below", gap=4)
    l.label(B, "(b, R)", pos="right", gap=5)
    l.label(B2, "(b', R')", pos="below", gap=5)
    r.arrow(B, END, color="ink", width=0.8)
    flag(r, R @ R2, END)
    r.label(0.55 * B, "b", pos="above", gap=4)
    r.label((B + END) / 2, "Rb'", pos="above", gap=5)
    r.label(END, "(b + Rb', RR')", pos="below", gap=10)
