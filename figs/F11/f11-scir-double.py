"""F11, Chapter 8, fig:scir-double. The total space of the family over the circle with fiber 2 and the swap.

Below is the circle S^1 as an ellipse, with base on its right side. Above it is one closed curve that goes twice
around. Over base it passes through two points on a dashed vertical line, named 0 and 1. The program draws the
curve as theta -> (cos theta, sin theta) plus a height that changes with cos(theta/2), for theta from 0 to 4 pi.
It checks that the curve is closed, that it passes over base at the two named points (at theta = 0 and theta =
2 pi), and that the first trip (drawn in the accent color) goes from 0 to 1 while the second goes from 1 to 0.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 3.6, 2.4
CX, RX, RY = 1.8, 1.2, 0.27
YC, Y1, D = 0.4, 1.55, 0.3          # the height of the circle, the middle height of the cover, half the gap


def cover(th):
    return np.array([CX + RX * math.cos(th), Y1 + RY * math.sin(th) + D * math.cos(th / 2)])


BASE = np.array([CX + RX, YC])
P0, P1 = cover(0.0), cover(2 * math.pi)
assert np.allclose(cover(4 * math.pi), P0)                       # the curve is closed
assert abs(P0[0] - BASE[0]) < 1e-12 and abs(P1[0] - BASE[0]) < 1e-12
assert P0[1] > P1[1] + 0.5                                       # 0 lies above 1
FIRST = np.array([cover(t) for t in np.linspace(0, 2 * math.pi, 181)])
SECOND = np.array([cover(t) for t in np.linspace(2 * math.pi, 4 * math.pi, 181)])
assert np.allclose(FIRST[0], P0) and np.allclose(FIRST[-1], P1) and np.allclose(SECOND[-1], P0)

ALT = ("An ellipse at the bottom is the circle, with base on its right. Above it one closed curve goes twice "
       "around. A dashed line rises from base and meets the curve at two points, 0 above and 1 below. The colored "
       "first trip goes from 0 to 1, and the second trip goes from 1 back to 0.")


@figure("f11-scir-double", size=(W, H), alt=ALT)
def double(c):
    c.view(0, W, 0, H)
    th = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([CX + RX * np.cos(th), YC + RY * np.sin(th)], axis=1), color="ink", width=0.9, closed=True)
    c.curve(FIRST, width=1.2)
    c.arrow(FIRST[-10], FIRST[-1], color="accent", width=1.2)
    c.path(SECOND, color="ink", width=0.8)
    c.arrow(SECOND[-10], SECOND[-1], color="ink", width=0.8)
    c.path([BASE, P0 + np.array([0, 0.15])], color="muted", width=0.4, dash="dashed")
    c.point(BASE, r=1.8)
    c.label(BASE, r"\mathrm{base}", pos="below right", size="footnotesize")
    c.point(P0, r=1.8)
    c.label(P0, r"0_{\mathbf{2}}", pos="right", size="footnotesize")
    c.point(P1, r=1.8)
    c.label(P1, r"1_{\mathbf{2}}", pos="right", size="footnotesize")
    c.label((CX - RX - 0.05, YC), "S^1", pos="left", size="footnotesize")
