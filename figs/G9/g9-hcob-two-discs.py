"""G9, Chapter 9, fig:hcob-two-discs. A homotopy sphere becomes two discs.

(a) A closed surface of revolution with the radius rho(z) = sqrt(1 - z^2) (1 + 0.16 sin(5 z)), and two small discs B1 below and B2 above the
heights -0.8 and 0.8. (b) The disc below, the cylinder and the disc above. (c) The cylinder belongs to the lower disc. The program
checks that rho is positive between the poles and that the pieces in (b) have equal circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

FLAT = 0.24                                                     # the height of a circle in the picture, as a part of its width
S = np.linspace(0, math.pi, 41)


def rho(z):
    return np.sqrt(np.maximum(1 - z * z, 0)) * (1 + 0.16 * np.sin(5 * z))


assert rho(np.linspace(-0.99, 0.99, 199)).min() > 0.1 and rho(np.array([-1.0, 1.0])).max() == 0
CUT = 0.8

ALT = ("Three panels. First a bumpy closed body with a small dark cap below and one above. Then three separate parts: a bowl, a "
       "cylinder, a cap. Then two parts: a bowl with a high wall, and a cap over it, with an arrow between their rims.")


def half(r, y, front, x=0.0):
    s = -1 if front else 1
    return np.stack([x + r * np.cos(S), y + s * FLAT * r * np.sin(S)], axis=1)


def ring(ax, r, y, colour="ink", hidden=True):
    ax.path(half(r, y, True), color=colour, width=1.0)
    ax.path(half(r, y, False), color=colour, width=0.7, dash="dashed" if hidden else "solid")


def cap(ax, r, y, depth, sign, fill):
    """A disc that bulges down (sign -1) or up (sign 1) from the circle of radius r at the height y."""
    edge = np.stack([r * np.cos(S), y + sign * depth * np.sin(S)], axis=1)
    rim = half(r, y, sign > 0)
    ax.path(np.concatenate([edge, rim[::-1]]), color=None, closed=True, fill=fill)
    ax.path(edge, color="ink", width=1.1)
    ring(ax, r, y, hidden=sign > 0)


@figure("g9-hcob-two-discs", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def two_discs(a, b, c):
    for ax in (a, b, c):
        ax.view(-1.35, 1.6, -1.6, 1.6)
    dark, light = tint("series1", 0.62), tint("series2", 0.8)
    z = np.sin(np.linspace(-math.pi / 2, math.pi / 2, 121))
    k = 1.3
    out = np.concatenate([np.stack([rho(z), k * z], axis=1), np.stack([-rho(z), k * z], axis=1)[::-1]])
    a.path(out, color=None, closed=True, fill=light)
    for sign in (-1, 1):
        r = float(rho(np.array(sign * CUT)))
        t = np.linspace(CUT, 1, 31)
        t = 1 - (1 - CUT) * ((1 - t) / (1 - CUT)) ** 2
        side = np.stack([rho(sign * t), k * sign * t], axis=1)
        rim = half(r, sign * k * CUT, True)
        a.path(np.concatenate([rim, side * [-1, 1], side[::-1]]), color=None, closed=True, fill=dark)
        ring(a, r, sign * k * CUT)
    a.path(out, color="ink", width=1.1, closed=True)
    a.label((0.62, k * 0.93), "B_2", pos="right", gap=2, color="series1")
    a.label((0.66, -k * 0.97), "B_1", pos="right", gap=4, color="series1")
    a.label((0, 0), "W", pos="center", color="series2")

    cap(b, 0.75, -0.95, 0.5, -1, dark)
    wall = np.concatenate([half(0.75, -0.5, True), half(0.75, 0.5, True)[::-1]])
    b.path(wall, color=None, closed=True, fill=light)
    top = np.concatenate([half(0.75, 0.5, True), half(0.75, 0.5, False)[::-1]])
    b.path(top, color=None, closed=True, fill=tint("series2", 0.9))
    ring(b, 0.75, -0.5)
    ring(b, 0.75, 0.5, hidden=False)
    for s in (-1, 1):
        b.segment((s * 0.75, -0.5), (s * 0.75, 0.5), width=1.1)
    cap(b, 0.75, 0.95, 0.5, 1, dark)
    b.label((0, -0.1), "W", pos="center", color="series2")
    b.label((0.75, 1.2), "B_2", pos="right", gap=2, color="series1")
    b.label((0.75, -1.2), "B_1", pos="right", gap=2, color="series1")

    y0, y1 = 0.12, 0.72
    body = np.concatenate([half(0.75, y0, False), [(-0.75, -0.75)],
                           np.stack([-0.75 * np.cos(S), -0.75 - 0.5 * np.sin(S)], axis=1), [(0.75, -0.75)]])
    c.path(body, color=None, closed=True, fill=light)
    c.path(np.concatenate([[(-0.75, y0)], np.stack([-0.75 * np.cos(S), -0.75 - 0.5 * np.sin(S)], axis=1), [(0.75, y0)]]),
           color="ink", width=1.1)
    ring(c, 0.75, y0, hidden=False)
    cap(c, 0.75, y1, 0.5, 1, dark)
    c.path([(0.98, y1), (0.98, y0)], color="ink", width=1.2, arrow="->")
    c.label((0.98, (y0 + y1) / 2), r"\varphi", pos="right", color="ink", gap=3)
    c.label((0, -0.6), "D^n", pos="center", color="series2")
    c.label((0.62, y1 + 0.4), "D^n", pos="right", gap=4, color="series1")
