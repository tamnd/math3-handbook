"""G5, Chapter 2, fig:fgrp-lifting-square. Homotopy lifting on a grid of 4 x 4 small squares.

The picture uses the map F(s, t) = p(1.2 s + 0.6 t) of the square to the circle, where p(x) = (cos 2 pi x, sin 2 pi x),
with x~_0 = 0. The small squares S_ij = [i/4, (i+1)/4] x [j/4, (j+1)/4] are numbered 1 to 16 row by row from the lower
left. (a) The squares 1 to 6 are done; the square 7, which is S_21, is next, and its lower and left sides, where it meets
the squares done, are thick. (b) The values of the lift 1.2 s + 0.6 t on S_21 fill [0.75, 1.2], so F maps S_21 into the
arc U_+ = S^1 minus (-1, 0), and the lift of S_21 lies in the interval J = (1/2, 3/2) of p^{-1}(U_+). The program
checks that F maps each small square into U_+ or U_-, so N = 4 serves as in the proof, that S_21 goes into U_+ only,
and that the lift of S_21 lies in J.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N, CS, CT = 4, 1.2, 0.6


def lift_range(i, j):
    lo = CS * i / N + CT * j / N
    return lo, lo + (CS + CT) / N


def in_plus(lo, hi):
    return math.floor(lo + 0.5) == math.floor(hi + 0.5) and (hi + 0.5) % 1 != 0


def in_minus(lo, hi):
    return math.floor(lo) == math.floor(hi) and hi % 1 != 0


for i in range(N):
    for j in range(N):
        lo, hi = lift_range(i, j)
        assert in_plus(lo, hi) or in_minus(lo, hi)
LO, HI = lift_range(2, 1)
assert (LO, HI) == (0.75, 1.2)
assert in_plus(LO, HI) and not in_minus(LO, HI)
assert 0.5 < LO and HI < 1.5

C, RC = np.array([0.75, 1.45]), 0.6


def on_circle(x):
    a = 2 * math.pi * x
    return C + RC * np.array([math.cos(a), math.sin(a)])


ALT = ("Two pictures. On the left a square cut into a 4 by 4 grid, with the small squares numbered 1 to 16 row by "
       "row from the lower left. The squares 1 to 6 are shaded. The square 7 has a thick lower side and a thick left "
       "side. On the right a circle with an open point on its left, marked U_+, and a thick arc on its right marked "
       "with the image of the square 7. Below it the real line with open points at the half integers; the interval J "
       "from 1/2 to 3/2 is shaded and holds a thick segment, the lift of the square 7. An arrow p points from the "
       "line up to the circle.")


@figure("g5-fgrp-lifting-square", size=(FULL * 0.9, 2.2), panels=2, ratios=(1, 1.45), alt=ALT)
def plot(a, b):
    for j in range(N):
        for i in range(N):
            n = j * N + i + 1
            x0, y0 = i / N, j / N
            if n <= 6:
                a.region([(x0, y0), (x0 + 0.25, y0), (x0 + 0.25, y0 + 0.25), (x0, y0 + 0.25)], color="accent")
            a.label((x0 + 0.125, y0 + 0.125), str(n), pos="center", size="footnotesize")
    for k in range(N + 1):
        a.segment((k / N, 0), (k / N, 1), color="ink", width=0.5)
        a.segment((0, k / N), (1, k / N), color="ink", width=0.5)
    a.path([(0.5, 0.5), (0.5, 0.25), (0.75, 0.25)], color="accent", width=1.8)
    a.label((0, 0), "(0, 0)", pos="below left", size="footnotesize")
    a.label((0.5, -0.02), "s", pos="below")
    a.label((-0.02, 0.5), "t", pos="left")

    b.circle(C, RC, color="ink", width=0.6)
    b.curve([on_circle(x) for x in np.linspace(LO, HI, 61)], color="accent", width=1.8)
    b.point(C + np.array([-RC, 0]), r=1.8, hollow=True)
    b.label(on_circle(0.375), "U_+", pos="above left")
    b.label(on_circle(1.0), "F(S_{21})", pos="right")
    b.region([(0.5, -0.07), (1.5, -0.07), (1.5, 0.07), (0.5, 0.07)], color="accent")
    b.segment((-0.6, 0), (2.25, 0), color="ink", width=0.6)
    b.segment((LO, 0), (HI, 0), color="accent", width=1.8)
    for k in (0, 1, 2):
        b.segment((k, -0.04), (k, 0.04), color="ink", width=0.5)
        b.label((k, -0.05), str(k), pos="below", size="footnotesize")
    for h in (-0.5, 0.5, 1.5):
        b.point((h, 0), r=1.6, hollow=True)
    b.label((1.0, 0.07), "J", pos="above")
    b.label((2.25, 0), "\\mathbb{R}", pos="right")
    b.arrow((-0.25, 0.25), (-0.25, 1.1), width=0.6, label="p", pos="left", at=0.5)
