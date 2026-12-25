"""N5, Chapter 13, fig:ell-torus.

Panel (a): a fundamental parallelogram with its opposite sides marked: the bottom and the top side with one arrow, the
left and the right side with two arrows. The translation by w2 glues the bottom side to the top side, and the
translation by w1 glues the left side to the right side. Panel (b): the surface that the gluing gives, a torus, drawn as
a wire frame of the surface ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 2, r = 0.8, seen from a height
of 30 degrees. The image of the bottom side is the circle v = 0 (the outer equator) and the image of the left side is the
circle u = 0 (a meridian).

The method: the program projects the circles of the surface and checks that the two marked circles meet in exactly one
point, the image of the corner 0.
"""

import math

from mhb.figlib import FULL, figure

W1, W2 = complex(1.6, 0), complex(0.5, 1.2)
R, RR = 2.0, 0.8
EL = math.radians(30)


def surf(u, v):
    return ((R + RR * math.cos(v)) * math.cos(u), (R + RR * math.cos(v)) * math.sin(u), RR * math.sin(v))


def proj(p):
    x, y, z = p
    return (x, y * math.sin(EL) + z * math.cos(EL))


N = 240
EQ = [surf(2 * math.pi * j / N, 0) for j in range(N + 1)]
MER = [surf(-math.pi / 3, 2 * math.pi * j / N) for j in range(N + 1)]
common = [p for p in EQ if min(math.dist(p, q) for q in MER) < 1e-9]
assert len({(round(p[0], 6), round(p[1], 6)) for p in common}) == 1

ALT = ("Two panels. On the left, a slanted parallelogram whose bottom and top sides carry one arrow each, pointing the "
       "same way, and whose left and right sides carry two arrows each. On the right, a torus drawn as a wire frame of "
       "circles, with one circle around the outside marked in the colour of the bottom side and one small circle "
       "around the tube marked in the colour of the left side.")


def pt(z):
    return (z.real, z.imag)


def mid_arrow(c, p, q, color, n):
    for k in range(n):
        t0 = 0.42 + 0.1 * k
        a = p + t0 * (q - p)
        b = p + (t0 + 0.08) * (q - p)
        c.arrow(pt(a), pt(b), color=color, width=1.2)


@figure("n5-ell-torus", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def torus(a, b):
    a.view(-0.3, 2.4, -0.35, 1.5)
    a.region([pt(0), pt(W1), pt(W1 + W2), pt(W2)], color="muted")
    a.segment(pt(0), pt(W1), color="series1", width=1.2)
    a.segment(pt(W2), pt(W1 + W2), color="series1", width=1.2)
    a.segment(pt(0), pt(W2), color="series2", width=1.2)
    a.segment(pt(W1), pt(W1 + W2), color="series2", width=1.2)
    mid_arrow(a, 0, W1, "series1", 1)
    mid_arrow(a, W2, W1 + W2, "series1", 1)
    mid_arrow(a, 0, W2, "series2", 2)
    mid_arrow(a, W1, W1 + W2, "series2", 2)
    a.point(pt(0), "0", pos="below left")
    a.caption = "Opposite sides are glued"
    b.view(-3.1, 3.1, -1.9, 1.9)
    for k in range(24):
        u = 2 * math.pi * k / 24
        b.curve([proj(surf(u, 2 * math.pi * j / 96)) for j in range(97)], color="muted", width=0.35)
    for k in range(8):
        v = 2 * math.pi * k / 8
        b.curve([proj(surf(2 * math.pi * j / 192, v)) for j in range(193)], color="muted", width=0.35)
    b.curve([proj(p) for p in EQ], color="series1", width=1.2)
    b.curve([proj(p) for p in MER], color="series2", width=1.2)
    b.point(proj(surf(-math.pi / 3, 0)), r=1.6)
    b.caption = "The torus"
