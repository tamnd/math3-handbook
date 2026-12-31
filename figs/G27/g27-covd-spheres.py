"""G27, Chapter 4, fig:covd-spheres. A closed set in a disc, and the sphere S^1 as the boundary of a square.

(a) The disc X of radius 1 and the closed set A made of the arcs from 20 to 160 degrees and from 200 to 340 degrees of
its boundary. (b) S^1 drawn as the boundary of [-1, 1]^2, and the radial map rho_c of Section 4.5 from the point
c = (0.2, 0.1): rho_c(y) = c + (y - c) / mu_c(y - c), with mu_c(z) the largest of z_i / (1 - c_i) and -z_i / (1 + c_i).
The program checks that rho_c(y) lies on the boundary, on the ray from c through y, and that rho_c fixes boundary
points.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint

C = (0.2, 0.1)


def mu(z):
    return max(max(z[i] / (1 - C[i]), -z[i] / (1 + C[i])) for i in range(2))


def rho(y):
    z = (y[0] - C[0], y[1] - C[1])
    m = mu(z)
    return (C[0] + z[0] / m, C[1] + z[1] / m)


def sup(p):
    return max(abs(p[0]), abs(p[1]))


INNER = [(0.5 * math.cos(math.radians(t)), 0.5 * math.sin(math.radians(t))) for t in (15, 135, 250)]
for y in INNER:
    r = rho(y)
    assert abs(sup(r) - 1) < 1e-12
    cross = (y[0] - C[0]) * (r[1] - C[1]) - (y[1] - C[1]) * (r[0] - C[0])
    dot = (y[0] - C[0]) * (r[0] - C[0]) + (y[1] - C[1]) * (r[1] - C[1])
    assert abs(cross) < 1e-12 and dot > 0
BOUNDARY = [(-1 + k / 50, s) for k in range(101) for s in (-1, 1)] + [(s, -1 + k / 50) for k in range(101)
                                                                         for s in (-1, 1)]
assert all(math.dist(rho(p), p) < 1e-12 for p in BOUNDARY)

ALT = ("Two panels. (a) A shaded disc labelled X. Two thick arcs of its boundary, an upper one and a lower one, form "
       "the closed set A. (b) The boundary of a square, labelled as the circle S^1. From a point c near the centre, "
       "three dashed rays pass through three inner points y and end on the boundary of the square, where dots mark "
       "the images of the points under the radial map.")


@figure("g27-covd-spheres", size=(FULL * 0.9, 1.7), panels=2, alt=ALT)
def plot(a, b):
    a.circle((0, 0), 1, color="muted", width=0.7, fill=tint("muted", 0.85), layer=FILL)
    a.arc((0, 0), 1, 20, 160, color="series1", width=2.2)
    a.arc((0, 0), 1, 200, 340, color="series1", width=2.2)
    a.label((0, 0), "X", pos="center", size="scriptsize")
    a.label((0, 1), "A", pos="above", color="series1", size="scriptsize")
    a.label((0, -1), "A", pos="below", color="series1", size="scriptsize")
    a.view(-1.35, 1.35, -1.35, 1.35)
    b.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="series2", width=1.4, closed=True)
    b.label((-1, 1), "S^1", pos="above left", color="series2", size="scriptsize")
    for k, y in enumerate(INNER):
        r = rho(y)
        b.segment(C, r, color="muted", width=0.7, dash="dashed")
        b.point(y, "y" if k == 0 else None, pos="above", hollow=True, r=1.6, size="scriptsize")
        b.point(r, r"\rho_c(y)" if k == 0 else None, pos="right", color="series2", r=1.8, size="scriptsize")
    b.point(C, "c", pos="below", r=1.8, size="scriptsize")
    b.view(-1.5, 1.9, -1.35, 1.35)
