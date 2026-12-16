"""G3, Chapter 2, fig:gpc-secant.

Left: the simple closed curve r = 1 + 0.25 cos 2t + 0.2 sin 3t in polar coordinates, run counterclockwise from its
lowest point beta(0), with the secants from beta(0) to six later points of the curve. Right: the triangle Delta of
pairs 0 <= s1 <= s2 <= L, with small arrows that give the direction of the secant map psi at points of the left edge
s1 = 0 and of the top edge s2 = L, and the label psi = T on the diagonal.

The method: the program finds the lowest point on a fine grid and starts the curve there. It checks that every
secant from beta(0) has a positive second coordinate, that the angle of psi grows from 0 to pi along the left edge
and from pi to 2 pi along the top edge, and that the rotation index is 1 (thm:gpc-hopf).
"""

import math

import numpy as np

from g3kit import rotation_index
from mhb.figlib import FULL, figure


def polar(t):
    r = 1 + 0.25 * math.cos(2 * t) + 0.2 * math.sin(3 * t)
    return np.array([r * math.cos(t), r * math.sin(t)])


GRID = np.linspace(0, 2 * math.pi, 20001)
T0 = GRID[int(np.argmin([polar(t)[1] for t in GRID]))]


def beta(t):
    """The curve started at its lowest point, with period 1."""
    return polar(T0 + 2 * math.pi * t)


assert abs(rotation_index(beta, 0, 1) - 1) < 1e-9
P0 = beta(0)
for t in np.linspace(0.002, 0.998, 500):
    assert beta(t)[1] - P0[1] > 0


def psi(s1, s2, h=1e-6):
    if s1 == s2:
        v = beta(s1 + h) - beta(s1 - h)
    else:
        v = beta(s2) - beta(s1)
    return v / np.linalg.norm(v)


left = np.unwrap([math.atan2(*psi(0, s)[::-1]) for s in np.linspace(0, 1, 2001)])
top = np.unwrap([math.atan2(*psi(s, 1)[::-1]) for s in np.linspace(0, 1, 2001)])
assert abs(left[0]) < 1e-5 and abs(left[-1] - left[0] - math.pi) < 1e-3 and left.min() > -1e-3
assert abs(top[-1] - top[0] - math.pi) < 1e-3
SECANTS = (0.15, 0.3, 0.45, 0.6, 0.75, 0.9)
EDGE = (0.1, 0.25, 0.4, 0.55, 0.7, 0.85)
SIDE = 2.6        # the side of the triangle on the page
ALT = ("Two panels. Left: a rounded closed curve with a dot at its lowest point and six arrows from that dot to "
       "other points of the curve, all pointing upward. Right: a right triangle with corners labelled (0, 0), "
       "(0, L) and (L, L). Small arrows along its left side turn from right through up to left, and small arrows "
       "along its top side turn from left through down to right. The slanted side is labelled psi = T.")


@figure("g3-gpc-secant", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1), alt=ALT)
def secant(a, b):
    a.path([beta(t) for t in np.linspace(0, 1, 400)], color="ink", width=1.1, closed=True)
    for t in SECANTS:
        a.arrow(P0, beta(t), color="accent", width=0.7)
    a.arrow(P0, P0 + (0.5, 0), color="ink", width=1.0, label=r"\mathbf{T}(0)", pos="below")
    a.point(P0, r"\boldsymbol{\beta}(0)", pos="below left")
    corners = [(0, 0), (0, SIDE), (SIDE, SIDE)]
    b.path(corners, color="ink", width=0.9, closed=True)
    for p, lab, pos in zip(corners, ("(0, 0)", "(0, L)", "(L, L)"), ("below left", "above left", "above right")):
        b.point(p, lab, pos=pos, size="footnotesize")
    for s in EDGE:
        b.arrow((0, SIDE * s), np.array([0, SIDE * s]) + 0.28 * psi(0, s), color="accent", width=0.8)
        b.arrow((SIDE * s, SIDE), np.array([SIDE * s, SIDE]) + 0.28 * psi(s, 1), color="accent", width=0.8)
    b.label((0.55 * SIDE, 0.45 * SIDE), r"\boldsymbol{\psi} = \mathbf{T}", pos="below right", size="footnotesize")
    b.label((0, 0.5 * SIDE), r"0 \to \pi", pos="left", size="footnotesize", gap=12)
    b.label((0.5 * SIDE, SIDE), r"\pi \to 2\pi", pos="above", size="footnotesize", gap=12)
    b.label((SIDE, 0), r"s_1", pos="below")
    b.label((0, SIDE + 0.45), r"s_2", pos="left")
