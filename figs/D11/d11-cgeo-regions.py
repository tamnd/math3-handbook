"""D11, Chapter 10, fig:cgeo-regions. Four lines in general position, their bounded regions, and a large circle.

The four lines cut the plane into 11 regions. Three of them are bounded (shaded), as the count C(n-1, 2) says for
n = 4. A large circle that holds all crossing points meets the lines in 2n = 8 points, and its arcs between these
points lie in the 8 unbounded regions, one in each. The method: the program finds every region as the set of points
with a fixed sign pattern for the four lines, clips it to a large box, and counts the regions that are not empty and
the ones that do not touch the box. It checks the counts 11 and 3 and that the circle holds all crossings.
"""

import itertools
import math

from mhb.figlib import FULL, figure

# lines a x + b y = c
LINES = [(0.99, -0.14, 0.7), (0.64, 0.76, -0.8), (-0.09, 1.0, 0.8), (-0.7, 0.71, 0.7)]
BOX = 30.0
R = 2.9


def clip(poly, a, b, c, s):
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = s * (a * p[0] + b * p[1] - c), s * (a * q[0] + b * q[1] - c)
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1])))


CROSS = []
for (a, b, c), (d, e, f) in itertools.combinations(LINES, 2):
    det = a * e - b * d
    assert abs(det) > 0.1
    CROSS.append(((c * e - b * f) / det, (a * f - c * d) / det))
for p, q in itertools.combinations(CROSS, 2):
    assert math.dist(p, q) > 0.3
assert all(math.hypot(*p) < R - 0.3 for p in CROSS)

FACES, BOUNDED = [], []
for signs in itertools.product((1, -1), repeat=4):
    poly = [(-BOX, -BOX), (BOX, -BOX), (BOX, BOX), (-BOX, BOX)]
    for (a, b, c), s in zip(LINES, signs):
        poly = clip(poly, a, b, c, s)
        if not poly:
            break
    if poly and area(poly) > 1e-6:
        FACES.append(poly)
        if max(max(abs(x), abs(y)) for x, y in poly) < BOX - 1:
            BOUNDED.append(poly)
assert len(FACES) == 11 and len(BOUNDED) == math.comb(3, 2)


def meets(a, b, c):
    # points of the line a x + b y = c on the circle of radius R
    n = math.hypot(a, b)
    d = c / n
    h = math.sqrt(R * R - d * d)
    fx, fy = a / n * d, b / n * d
    tx, ty = -b / n, a / n
    return [(fx + h * tx, fy + h * ty), (fx - h * tx, fy - h * ty)]


ALT = ("Four long lines cross in six points inside a circle. Three small regions between the lines are shaded. The "
       "lines meet the circle in eight points, marked with dots.")


@figure("d11-cgeo-regions", size=(FULL, 2.6), alt=ALT)
def regions(c):
    c.view(-3.4, 3.4, -3.2, 3.2)
    for poly in BOUNDED:
        c.polygon(poly + poly[:1], fill="light", color="light", width=0.3)
    for a, b, k in LINES:
        p, q = meets(a, b, k)
        u = ((q[0] - p[0]) / R, (q[1] - p[1]) / R)
        c.segment((p[0] - 0.4 * u[0], p[1] - 0.4 * u[1]), (q[0] + 0.4 * u[0], q[1] + 0.4 * u[1]), width=1.0)
    c.circle((0.0, 0.0), R, color="muted", width=0.7, dash="dashed")
    for a, b, k in LINES:
        for p in meets(a, b, k):
            c.point(p, r=1.8, color="accent")
    for p in CROSS:
        c.point(p, r=1.5)
