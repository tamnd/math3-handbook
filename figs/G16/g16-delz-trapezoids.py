"""G16, Chapter 7, fig:delz-trapezoids. The trapezoids 0 <= x <= 1, 0 <= y <= 1 + k(1 - x) for k = 0, 1, 2, 3.

The program finds the inward normals and the numbers e_i with nu_(i-1) + nu_(i+1) = -e_i nu_i, and asserts that they
are 0, -k, 0, k for the lower, right, upper and left side. Their sum is 12 - 3 * 4 = 0.
"""

import math

import numpy as np

from mhb.figlib import figure

A = B = 1


def polygon(k):
    return [(0, 0), (B, 0), (B, A), (0, A + k * B)]


def normals(poly):
    """The primitive inward normals of the sides from corner i to corner i + 1, counterclockwise."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        x, y = q[0] - p[0], q[1] - p[1]
        g = math.gcd(x, y)
        out.append(np.array([-y // g, x // g]))
    return out


def numbers(poly):
    nu, out = normals(poly), []
    for i in range(4):
        total = nu[i - 1] + nu[(i + 1) % 4]
        e = -int(total @ nu[i]) // int(nu[i] @ nu[i])
        assert np.array_equal(total, -e * nu[i])
        out.append(e)
    return out


SELF = [numbers(polygon(k)) for k in range(4)]
for k, row in enumerate(SELF):
    assert row == [0, -k, 0, k] and sum(row) == 0

ALT = ("Four shaded trapezoids of the same width that stand side by side. The first is a square with the number 0 at "
       "each side. In the others the upper side falls to the right, and the left side is longer in each picture. The "
       "numbers at the left sides are 1, 2 and 3, at the right sides -1, -2 and -3, and 0 below and above.")


@figure("g16-delz-trapezoids", size=(5.2, 3.1), panels=4, alt=ALT)
def draw(*panels):
    for k, (c, row) in enumerate(zip(panels, SELF)):
        poly = polygon(k)
        c.region(poly, color="series1", k=0.82)
        c.path(poly, color="series1", width=1.4, closed=True)
        for i, where in enumerate(("below", "right", "above right" if k else "above", "left")):
            p, q = poly[i], poly[(i + 1) % 4]
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(row[i]), pos=where, size="footnotesize")
        c.view(-0.6, 1.7, -0.45, 4.1)
        c.caption = "$k = %d$" % k
