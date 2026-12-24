"""N20, Chapter 9, fig:fefl-annulus. The catenoid between two unit circles at the distance 1, and the areas of three fillings.

The program solves c cosh(h/2c) = 1 by bisection. It checks the area 5.992 for h = 1, the largest distance 1.3255, and that the catenoid and
the two discs have equal areas at h = 1.0554.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def root(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return (a + b) / 2


def distance(c):
    return 2 * c * math.acosh(1 / c)


def area(c):
    h = distance(c)
    return math.pi * (c * c * math.sinh(h / c) + c * h)


S = root(lambda s: s * math.tanh(s) - 1, 0.5, 3)
LOW = 1 / math.cosh(S)
WIDEST = distance(LOW)
C = root(lambda c: distance(c) - 1, LOW, 1 - 1e-12)
EQUAL = distance(root(lambda c: area(c) - 2 * math.pi, LOW, 1 - 1e-12))
assert np.allclose([WIDEST, C, area(C), EQUAL], [1.3255, 0.8483, 5.992, 1.0554], atol=5e-4)
z = np.linspace(-0.5, 0.5, 81)
SIDE = np.stack([C * np.cosh(z / C), z], axis=1)
assert np.allclose(SIDE[[0, -1], 0], 1)
A = np.linspace(0, 2 * math.pi, 145)
FLAT = 0.16
X, Y = 1.75, 0.27
CAT = [(0, 0)] + [(X * distance(c), Y * area(c)) for c in 1 - np.linspace(1e-3, math.sqrt(1 - LOW), 160) ** 2]
ALT = ("Two panels. (a) Two equal circles, one above the other, seen from the side as flat ellipses. Both are filled by shaded discs, and "
       "two curves that bend inward join them. (b) Three graphs over the distance h. A line for the cylinder rises from zero. A "
       "horizontal line belongs to the discs. The curve of the catenoid lies a little below the cylinder, crosses the line of the discs, "
       "and ends soon after it.")


def ellipse(y, a, b):
    s = A[(A >= a) & (A <= b)]
    return np.stack([np.cos(s), y + FLAT * np.sin(s)], axis=1)


@figure("n20-fefl-annulus", size=(FULL * 0.95, 2.6), panels=2, share=False, ratios=[1, 1.2], alt=ALT)
def draw(one, two):
    one.region(np.concatenate([SIDE, SIDE[::-1] * (-1, 1)]), color="series1", k=0.88)
    for y in (0.5, -0.5):
        one.region(ellipse(y, 0, 7), color="series2", k=0.75)
        one.path(ellipse(y, 0, 7), closed=True, color="ink", width=1.2)
    one.path(SIDE, color="series1", width=1.4)
    one.path(SIDE * (-1, 1), color="series1", width=1.4)
    one.segment((1.3, -0.5), (1.3, 0.5), color="muted", width=0.7, both=False)
    one.tick((1.3, -0.5), (1, 0), color="muted")
    one.tick((1.3, 0.5), (1, 0), color="muted")
    one.label((1.3, 0), "h", pos="right", gap=4)
    top = 1.4
    two.axes(0, X * top, 0, Y * 2 * math.pi * top, xlabel="h", ylabel="", xticks=(X, X * WIDEST), xticklabels=("1", "1.33"),
             yticks=(Y * 2 * math.pi,), yticklabels=(r"2\pi",), over=0.25)
    two.segment((0, 0), (X * top, Y * 2 * math.pi * top), color="muted", width=1.2, dash="dashed")
    two.segment((0, Y * 2 * math.pi), (X * top, Y * 2 * math.pi), color="series2", width=1.4)
    two.path(CAT, color="series1", width=1.6)
    two.point(CAT[-1], color="series1", r=1.7)
    two.segment((X * WIDEST, 0), CAT[-1], color="muted", width=0.5, dash="dashed")
    two.text((X * 0.35, Y * 2 * math.pi), "discs", pos="above", color="series2", gap=3)
    two.text((X * 1.27, Y * 2 * math.pi * 1.27), "cylinder", pos="above left", color="muted", gap=3)
    two.text((X * 0.62, Y * 3.6), "catenoid", pos="below right", color="series1", gap=3)
