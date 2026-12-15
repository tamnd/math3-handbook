"""N2, Chapter 15, fig:sg-stokes-cancellation.

The graph S of f(x, y) = 0.2 (x^2 - y^2) + 0.1 x y over the square [-1, 1]^2 with the upward normal, cut into the four
patches over the quarters of the square. Each patch carries its boundary curve, drawn inside the patch as the image
of the boundary of the quarter shrunk by 0.12, with two arrows on each side in the counterclockwise direction seen
from above, and the normal (-f_x, -f_y, 1) at its centre, at 0.4 times its length. The outer edge of S is drawn
thick.

The method: the program draws the cells from back to front, then the curves, the arrows and the normals on top; the
four patches get slightly different shades. It checks that each cell faces the eye, so nothing hides the curves, and
it checks the cancellation: the sides of the four quarters, as directed pieces, are the four sides of the big square,
each cut in two, together with the inner pieces, each used once in each direction.
"""

from collections import Counter

import numpy as np

from mhb.figlib import figure, tint

VIEW = (-55, 40)
QUARTERS = [(-1, 0, -1, 0), (0, 1, -1, 0), (0, 1, 0, 1), (-1, 0, 0, 1)]
SHADES = [0.0, 0.05, 0.0, 0.05]
D = 0.12


def f(x, y):
    return 0.2 * (x * x - y * y) + 0.1 * x * y


def r(x, y):
    return np.array([x, y, f(x, y)])


def normal(x, y):
    return np.array([-(0.4 * x + 0.1 * y), -(-0.4 * y + 0.1 * x), 1.0])


def loop(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def pieces(poly):
    return [(poly[k], poly[(k + 1) % len(poly)]) for k in range(len(poly))]


count = Counter(p for q in QUARTERS for p in pieces(loop(*q)))
outer = {p for p in count if (p[1], p[0]) not in count}
assert all(count[p] == 1 for p in count)
assert len(outer) == 8 and all(abs(p[0][0]) == 1 or abs(p[0][1]) == 1 for p in outer)
assert all(abs(p[0][0]) == 1 and p[0][0] == p[1][0] or abs(p[0][1]) == 1 and p[0][1] == p[1][1] for p in outer)
ALT = ("A gently curved square surface seen from above at an angle, cut into four patches. Inside each patch a "
       "closed loop with arrows runs counterclockwise, and an arrow stands up from its middle. Where two patches "
       "meet, the two loops run side by side in opposite directions. The outer edge of the surface is drawn thick.")


@figure("n2-stokes-cancellation", size=(3.6, 2.6), view=VIEW, alt=ALT)
def cancellation(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    quads = []
    n = 12
    for (a, b, cc, d), sh in zip(QUARTERS, SHADES):
        gx, gy = np.linspace(a, b, n + 1), np.linspace(cc, d, n + 1)
        for i in range(n):
            for j in range(n):
                pts = [r(gx[i], gy[j]), r(gx[i + 1], gy[j]), r(gx[i + 1], gy[j + 1]), r(gx[i], gy[j + 1])]
                nn = normal((gx[i] + gx[i + 1]) / 2, (gy[j] + gy[j + 1]) / 2)
                nn /= np.linalg.norm(nn)
                assert nn @ cam.eye > 0
                k = 0.66 + 0.26 * max(0.0, float(nn @ light)) - sh
                quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        c.path(cam.project(np.array(pts)), color=tint("accent", k - 0.04), width=0.1, closed=True,
               fill=tint("accent", k))
    s = np.linspace(0, 1, 21)
    for a, b, cc, d in QUARTERS:
        for p, q in pieces(loop(a + D, b - D, cc + D, d - D)):
            p, q = np.array(p, float), np.array(q, float)
            c.path([r(*((1 - t) * p + t * q)) for t in s], color="ink", width=0.7)
            for t in (0.3, 0.7):
                c.path([r(*((1 - t) * p + t * q)), r(*((0.97 - t) * p + (t + 0.03) * q))], color="ink",
                       width=0.7, arrow="->")
        m = ((a + b) / 2, (cc + d) / 2)
        c.path([r(*m), r(*m) + 0.4 * normal(*m)], color="accent", width=1.0, arrow="->")
    t = np.linspace(-1, 1, 41)
    for e in (-1, 1):
        c.path([r(x, e) for x in t], color="ink", width=1.3)
        c.path([r(e, y) for y in t], color="ink", width=1.3)
    c.label(r(1, -1), "S", pos="below right")
