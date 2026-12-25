"""G13, Chapter 5, fig:mph-semicontinuity. The blow-up of the plane at the origin and the dimension of its fibres.

The surface is drawn as the points (r cos a, r sin a, a) with -1 <= r <= 1 and 0 <= a <= pi. The points with r = 0 are the
exceptional curve, and the line of the direction a lies at the height a. The eye is lower for the surface than for the plane.
"""

import math

from mhb.figlib import FULL, figure, tint

N, LOW, DEPTH, UP, R, SHIFT = 8, 0.13, 0.42, 0.95, 1.7, 6.0
ANGLES = [math.pi * k / N for k in range(N + 1)]


def surface(r, a):
    x, y = r * math.cos(a), r * math.sin(a)
    return x, LOW * y + UP * a


def plane(r, a):
    x, y = r * math.cos(a), r * math.sin(a)
    return x + SHIFT, DEPTH * y + UP * math.pi / 2


assert all(abs(surface(r, 0)[0] - surface(-r, math.pi)[0]) < 1e-12 for r in (0.3, 1.0))

ALT = ("Left, a twisted surface like a spiral staircase around a thick vertical curve, the fibre over the origin. "
       "Eight straight lines on the surface cross the curve at different heights, and the highest and the lowest are "
       "its edges. An arrow with the letter beta leads to the right picture, the plane as a disc with lines through "
       "the origin. The origin has the label dim = 1, and another point has the label dim = 0.")


@figure("g13-mph-semicontinuity", size=(FULL, 2.5), alt=ALT)
def semicontinuity(c):
    fine = [math.pi * k / 96 for k in range(97)]
    for a0, a1 in zip(fine, fine[1:]):
        for s in (1, -1):
            c.path([surface(0, a0), surface(s * R, a0), surface(s * R, a1), surface(0, a1)], color=None, closed=True,
                   fill=tint("accent", 0.85), layer=0)
    for s in (1, -1):
        c.curve([surface(s * R, a) for a in fine], color="muted", width=0.7)
    for a in ANGLES:
        c.segment(surface(-R, a), surface(R, a), color="muted", width=0.8)
    c.segment(surface(0, 0), surface(0, math.pi), color="accent", width=2.0)
    ring = [plane(R, 2 * math.pi * k / 96) for k in range(96)]
    c.path(ring, color="muted", width=0.7, closed=True, fill=tint("accent", 0.85), layer=0)
    for a in ANGLES[:-1]:
        c.segment(plane(-R, a), plane(R, a), color="muted", width=0.8)
    c.point(plane(0, 0), color="accent", r=2.8)
    mid = UP * math.pi / 2
    c.arrow((R + 0.5, mid), (SHIFT - R - 0.4, mid), width=0.8)
    c.label(((R + SHIFT - R) / 2 + 0.05, mid), r"\beta", pos="above", gap=4)
    c.label(surface(0, math.pi), r"\beta^{-1}(0)", pos="above", gap=5, color="accent", size="footnotesize")
    q = plane(0.75 * R, math.pi / N)
    c.point(q, color="ink", r=2.0)
    c.segment((SHIFT - 0.55, mid + 1.35), (SHIFT - 0.04, mid + 0.1), color="ink", width=0.5)
    c.label((SHIFT - 0.55, mid + 1.35), r"\dim \beta^{-1}(0) = 1", pos="above", gap=3, size="footnotesize")
    c.segment((SHIFT + 1.0, mid - 1.25), (q[0] - 0.02, q[1] - 0.08), color="ink", width=0.5)
    c.label((SHIFT + 1.0, mid - 1.25), r"\dim \beta^{-1}(P) = 0", pos="below", gap=3, size="footnotesize")
