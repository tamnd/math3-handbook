"""N5, Chapter 5, fig:laur-infinity.

(a) The outside |z| > 2 with the points 2.5, 3i and -4 - 2i. (b) Its image 0 < |w| < 0.5 under w = 1/z, with the
images 0.4, -i/3 and -0.2 + 0.1i.

The method: the program computes the images and checks them against the caption.
"""

import math

from mhb.figlib import WIDE, figure

ZS = [2.5, 3j, -4 - 2j]
WS = [1 / z for z in ZS]
assert abs(WS[0] - 0.4) < 1e-12 and abs(WS[1] + 1j / 3) < 1e-12 and abs(WS[2] - (-0.2 + 0.1j)) < 1e-12
assert all(abs(z) > 2 for z in ZS) and all(0 < abs(w) < 0.5 for w in WS)
ALT = ("Two panels. On the left, a shaded band outside a circle of radius 2, with three marked points. On the "
       "right, a small shaded disc of radius one half with a hollow centre, with the three image points.")


def ring(r1, r2, m=200):
    o = [(r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    i = [(r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return o + i


@figure("n5-laur-infinity", size=(WIDE, 2.0), panels=2, share=False, aspect="equal", alt=ALT)
def infinity(a, b):
    a.view(-5, 5, -5, 5)
    a.region(ring(2, 4.8), color="accent", k=0.8)
    a.circle((0, 0), 2, color="accent", width=0.9)
    a.segment((-4.9, 0), (4.9, 0), color="muted", width=0.4)
    a.segment((0, -4.9), (0, 4.9), color="muted", width=0.4)
    for z, lab, pos in zip(ZS, ("2.5", "3i", "-4 - 2i"), ("below right", "right", "below")):
        a.point((z.real, z.imag), label=lab, pos=pos, size="scriptsize")
    a.caption = "$|z| > 2$"
    b.view(-0.62, 0.62, -0.62, 0.62)
    pts = [(0.5 * math.cos(2 * math.pi * k / 144), 0.5 * math.sin(2 * math.pi * k / 144)) for k in range(144)]
    b.region(pts, color="accent", k=0.8)
    b.circle((0, 0), 0.5, color="accent", width=0.9)
    b.segment((-0.6, 0), (0.6, 0), color="muted", width=0.4)
    b.segment((0, -0.6), (0, 0.6), color="muted", width=0.4)
    b.point((0, 0), hollow=True)
    for w, lab, pos in zip(WS, ("0.4", "-i/3", "-0.2 + 0.1i"), ("above", "right", "above left")):
        b.point((w.real, w.imag), label=lab, pos=pos, size="scriptsize")
    b.caption = "$0 < |w| < 0.5$"
