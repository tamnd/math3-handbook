"""N2, Chapter 15, fig:sg-divergence-source.

Three fields in the plane z = 0 on the square [-1, 1]^2: (a) the source (x, y), (b) the sink (-x, -y), (c) the
rotation (-y, x). Each panel shows the field at the points of a 5 x 5 grid, without the grid point inside Q, as grey
arrows of 0.25 times the true length, the square Q = [0.3, 0.7]^2 around (0.5, 0.5), and the field at the midpoints
of the four sides of Q in colour, at 0.35 times the true length.

The method: plain drawing in the plane. The program checks with central differences that the divergences are 2, -2
and 0, and it computes the flux out of Q side by side with Simpson's rule, which is exact for these linear fields: 2
area(Q), -2 area(Q) and 0, as the divergence predicts.
"""

import numpy as np

from mhb.figlib import FULL, figure

FIELDS = [(lambda p: np.array([p[0], p[1]]), 2.0),
          (lambda p: np.array([-p[0], -p[1]]), -2.0),
          (lambda p: np.array([-p[1], p[0]]), 0.0)]
A, B = 0.3, 0.7
SIDES = [((A, A), (B, A), (0, -1)), ((B, A), (B, B), (1, 0)), ((B, B), (A, B), (0, 1)), ((A, B), (A, A), (-1, 0))]


def div(F, p, h=1e-5):
    p = np.asarray(p, float)
    return ((F(p + [h, 0])[0] - F(p - [h, 0])[0]) + (F(p + [0, h])[1] - F(p - [0, h])[1])) / (2 * h)


def flux_out(F):
    total = 0.0
    for p, q, n in SIDES:
        p, q, n = np.array(p), np.array(q), np.array(n)
        m = (p + q) / 2
        total += np.linalg.norm(q - p) * (F(p) @ n + 4 * F(m) @ n + F(q) @ n) / 6
    return total


for F, d in FIELDS:
    for x in np.linspace(-1, 1, 5):
        for y in np.linspace(-1, 1, 5):
            assert abs(div(F, (x, y)) - d) < 1e-6
    assert abs(flux_out(F) - d * (B - A) ** 2) < 1e-12
ALT = ("Three square panels of arrows, each with a small square drawn near its upper right. Left: the arrows point "
       "away from the centre, and on the small square two short arrows point in and two longer ones point out. "
       "Middle: the arrows point to the centre, and on the small square two long arrows point in and two shorter "
       "ones point out. Right: the arrows circle the centre; on the small square two arrows point in and two point "
       "out.")


def panel(c, F):
    for x in np.linspace(-1, 1, 5):
        for y in np.linspace(-1, 1, 5):
            p = np.array([x, y])
            if A <= x <= B and A <= y <= B:
                continue
            if np.linalg.norm(F(p)) > 1e-9:
                c.arrow(p, p + 0.25 * F(p), color="muted", width=0.6)
            else:
                c.point(p, r=1.0, color="muted")
    c.polygon([(A, A), (B, A), (B, B), (A, B)], color="ink", width=0.8)
    for p, q, n in SIDES:
        m = (np.array(p) + np.array(q)) / 2
        c.arrow(m, m + 0.35 * F(m), color="accent", width=1.0)
    c.view(-1.3, 1.3, -1.3, 1.3)


@figure("n2-divergence-source", size=(FULL, 1.9), panels=3, alt=ALT)
def sources(a, b, c):
    for canvas, (F, d), name in zip((a, b, c), FIELDS, (r"(x, y, 0)", r"(-x, -y, 0)", r"(-y, x, 0)")):
        panel(canvas, F)
        canvas.caption = rf"${name}$, div ${d:g}$"
