"""G2, Chapter 12, fig:erl-transfer. The medians of a triangle, moved from the equilateral triangle by an affine map.

The equilateral triangle has its corners on the unit circle at 90, 210 and 330 degrees, so its centre is 0. The affine
map is f(u) = N u + t with N = ((1.2, 0.7), (0, 0.8)) and t = (3, 0). The program checks that f maps the midpoint
of each side to the midpoint of the image side, that the three image medians pass through f(0) and that f(0) divides
each of them in the ratio 2 : 1, and that the image medians are not perpendicular to the sides (so they are not
altitudes), while the medians of the equilateral triangle are.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (90, 210, 330)]
N, SHIFT = np.array([[1.2, 0.7], [0.0, 0.8]]), np.array([3.0, 0.0])


def f(u):
    return N @ u + SHIFT


def mids(tri):
    return [(tri[(i + 1) % 3] + tri[(i + 2) % 3]) / 2 for i in range(3)]


IMG = [f(p) for p in T]
assert np.allclose([f(m) for m in mids(T)], mids(IMG))
G = f(np.zeros(2))
for i, m in enumerate(mids(IMG)):
    v, s = IMG[i], IMG[(i + 1) % 3] - IMG[(i + 2) % 3]
    assert abs((m - v)[0] * (G - v)[1] - (m - v)[1] * (G - v)[0]) < 1e-12       # G lies on the median
    assert np.allclose(G - v, 2 * (m - G))                                       # in the ratio 2 : 1
    assert abs((m - v) @ s) > 0.5                                                # not an altitude
    assert abs((mids(T)[i] - T[i]) @ (T[(i + 1) % 3] - T[(i + 2) % 3])) < 1e-12  # an altitude of T

ALT = ("Two triangles. Left: an equilateral triangle with its three medians, which meet at its centre and are "
       "perpendicular to the sides. Right: a slanted image triangle with the images of the medians, which still join "
       "each corner to the midpoint of the opposite side and still meet in one point, f of 0, but are no longer "
       "perpendicular to the sides.")


@figure("g2-erl-transfer", size=(FULL * 0.85, 1.8), alt=ALT)
def transfer(c):
    # The labels of the centres sit in a gap between the medians.
    for tri, centre, name, pos, gap in ((T, np.zeros(2), "0", 60, 4.0), (IMG, G, "f(0)", 105, 8.0)):
        c.region(tri)
        c.polygon(tri, color="ink", width=0.9)
        for v, m in zip(tri, mids(tri)):
            c.segment(v, m, color="accent", width=0.9)
            c.point(m, r=1.3)
        c.point(centre)
        c.label(centre, name, pos=pos, gap=gap)
    m = mids(T)[0]
    c.right_angle(m, T[1], T[0])
    c.arrow((1.15, 0.25), (2.0, 0.25), label="f", pos="above", at=0.5)
