"""G9, Chapter 9, fig:hcob-opening. The same cobordism with many handles and as a cylinder.

(a) A collar on V, four strips (1-handles) and four lids (2-handles) under them. Two of the strips stand on other strips. The
upper boundary V' is the highest point of the picture over each x. The program checks that this outline lies above the collar.
(b) The cylinder.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

LONG, COLLAR, HALF = 5.6, 0.4, 0.11


def bezier(p, d0, q, d1):
    s = np.linspace(0, 1, 121)[:, None]
    p, q = np.asarray(p, float), np.asarray(q, float)
    c1, c2 = p + d0, q + d1
    x = (1 - s) ** 3 * p + 3 * s * (1 - s) ** 2 * c1 + 3 * s * s * (1 - s) * c2 + s ** 3 * q
    d = 3 * (1 - s) ** 2 * (c1 - p) + 6 * s * (1 - s) * (c2 - c1) + 3 * s * s * (q - c2)
    d /= np.linalg.norm(d, axis=1)[:, None]
    return x, np.stack([-d[:, 1], d[:, 0]], axis=1)


UP = np.array([0, 1.0])
# from the last strip to the first one: (left foot, right foot, height of the control points)
FEET = [((2.75, 1.4), (5.1, COLLAR), 1.35), ((1.15, 0.85), (3.0, 0.85), 1.1),
        ((2.6, COLLAR), (3.75, COLLAR), 0.75), ((0.55, COLLAR), (1.75, COLLAR), 0.75)]
STRIPS = []
for p, q, h in FEET:
    x, n = bezier(p, h * UP, q, h * UP)
    STRIPS.append((x + HALF * n, x - HALF * n))

XS = np.linspace(0, LONG, 561)
TOP = np.full_like(XS, COLLAR)
for outer, _ in STRIPS:
    o = outer[np.argsort(outer[:, 0])]
    y = np.interp(XS, o[:, 0], o[:, 1], left=-1, right=-1)
    TOP = np.maximum(TOP, y)
assert TOP.min() >= COLLAR and TOP[0] == TOP[-1] == COLLAR and TOP.max() > 1.8

ALT = ("Two panels. On the left a strip of ground with four arches. The space under each arch is filled, and two arches stand on "
       "other arches. The line V is the bottom, and the uneven upper outline is V'. On the right a plain rectangle with the "
       "bottom line V and the top line V'.")


@figure("g9-hcob-opening", size=(FULL, 1.55), panels=2, share=True, alt=ALT)
def opening(a, b):
    for ax in (a, b):
        ax.view(-0.45, LONG + 0.1, -0.12, 2.6)
    a.region([(0, 0), (LONG, 0), (LONG, COLLAR), (0, COLLAR)], color="muted", k=0.72)
    for outer, inner in STRIPS:
        lid = np.concatenate([[(inner[0, 0], COLLAR)], inner, [(inner[-1, 0], COLLAR)]])
        a.path(lid, color=None, closed=True, fill=tint("series2", 0.72))
        a.path(np.concatenate([outer, inner[::-1]]), color="series1", width=0.7, closed=True, fill=tint("series1", 0.62))
    a.region([(0, 0), (LONG, 0), (LONG, COLLAR), (0, COLLAR)], color="muted", k=0.72)
    a.path(np.stack([XS, TOP], axis=1), color="ink", width=1.6)
    a.segment((0, 0), (LONG, 0), color="ink", width=1.6)
    a.label((0, 0), "V", pos="left", gap=3)
    a.label((0, COLLAR), "V'", pos="above left", gap=2)
    b.region([(0, 0), (LONG, 0), (LONG, 1.6), (0, 1.6)], color="muted", k=0.72)
    for x in np.linspace(0.4, LONG - 0.4, 7):
        b.segment((x, 0), (x, 1.6), color="muted", width=0.6)
    for y in (0, 1.6):
        b.segment((0, y), (LONG, y), color="ink", width=1.6)
    b.label((0, 0), "V", pos="left", gap=3)
    b.label((0, 1.6), "V'", pos="left", gap=3)
