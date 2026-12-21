"""G4, Chapter 3, fig:sie-section.

Two panels. (a) The level curves x + 0.25 y^2 = c of the submersion F(x, y) = x + 0.25 y^2 from R^2 to R, the
parabolas x = c - 0.25 y^2 for c = -1, -0.75, ..., 2, with the point p = (0.5, 1) on the level F = 0.75. The local
section sigma(c) = (c - 0.25 y(c)^2, y(c)) with y(c) = 1 + 0.3 (c - 0.75), for c in (0.15, 1.35), passes through p and
meets each level curve once. (b) The interval (0.15, 1.35) of R about F(p) = 0.75, the domain of sigma.

The program checks that F(sigma(c)) = c, that sigma(0.75) = p, and that sigma is smooth with a nonzero velocity.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def F(p):
    return p[0] + 0.25 * p[1] ** 2


def sigma(c):
    y = 1 + 0.3 * (c - 0.75)
    return np.array([c - 0.25 * y * y, y])


P = np.array([0.5, 1.0])
assert abs(F(P) - 0.75) < 1e-12 and np.allclose(sigma(0.75), P)
CS = np.linspace(0.15, 1.35, 61)
for c in CS:
    assert abs(F(sigma(c)) - c) < 1e-12
    v = (sigma(c + 1e-6) - sigma(c - 1e-6)) / 2e-6
    assert np.linalg.norm(v) > 0.5

X0, X1, Y0, Y1 = -1.5, 2.2, -1.6, 1.8
YS = np.linspace(Y0, Y1, 160)
ALT = ("Two panels. On the left, nested parabolas opening to the left, the level curves of a function, with a dot p "
       "on one of them and a short thick curve through p that crosses each nearby parabola once. On the right, a "
       "horizontal line with a marked interval about the value 0.75.")


@figure("g4-sie-section", size=(FULL, 2.2), panels=2, ratios=(1.6, 1), share=False, alt=ALT)
def section(a, b):
    a.view(X0, X1, Y0, Y1)
    a.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="muted", width=0.4, closed=True)
    for k in range(-4, 9):
        c = 0.25 * k
        pts = [(c - 0.25 * y * y, y) for y in YS if c - 0.25 * y * y >= X0]
        if len(pts) > 1:
            col, w = ("series4", 1.0) if k == 3 else ("series4", 0.5)
            a.path(pts, color=col, width=w)
    a.curve([sigma(c) for c in CS], color="series1", width=1.5)
    a.point(P, label="p", pos="above left", halo=True)
    a.label(sigma(1.35), r"\sigma", pos="above right", color="series1", size="footnotesize", halo=True)
    b.view(-0.3, 1.9, -0.6, 0.6)
    b.segment((-0.2, 0), (1.8, 0), color="muted", width=0.6)
    b.segment((0.15, 0), (1.35, 0), color="series1", width=2.0)
    b.point((0.15, 0), hollow=True, color="series1")
    b.point((1.35, 0), hollow=True, color="series1")
    b.point((0.75, 0), label="0.75", pos="below", size="footnotesize")
    b.label((1.8, 0), r"\mathbb{R}", pos="right", size="footnotesize")
