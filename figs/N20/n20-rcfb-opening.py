"""N20, Chapter 4, fig:rcfb-opening. The fifth stage of the Koch curve and three stages of the four-corner set.

The program checks the length (4/3)^5 of the stage of the Koch curve, and the number and the sum of the sides of the squares.
"""

import math

from mhb.figlib import FULL, figure


def koch(k):
    pts = [0j, 1 + 0j]
    turn = complex(0.5, math.sqrt(3) / 2)
    for _ in range(k):
        out = []
        for a, b in zip(pts, pts[1:]):
            d = (b - a) / 3
            out += [a, a + d, a + d + d * turn, a + 2 * d]
        pts = out + [pts[-1]]
    return pts


def corners(k):
    c = [0.0]
    for _ in range(k):
        c = [a / 4 for a in c] + [(a + 3) / 4 for a in c]
    return [(a, b) for a in c for b in c]


K = koch(5)
assert len(K) == 4 ** 5 + 1
assert math.isclose(sum(abs(b - a) for a, b in zip(K, K[1:])), (4 / 3) ** 5)
assert math.isclose(max(z.imag for z in K), math.sqrt(3) / 6)
for k in (1, 2, 3):
    assert len(set(corners(k))) == 4 ** k and math.isclose(len(corners(k)) * 4.0 ** -k, 1)
ALT = ("Four panels. (a) A jagged curve with a large bump in the middle and smaller and smaller bumps on every part. (b) Four "
       "squares in the corners of a large square. (c) Each of the four squares is replaced by four small squares in its "
       "corners. (d) The same step once more, with 64 tiny squares.")


@figure("n20-rcfb-opening", size=(FULL * 0.98, 1.45), panels=4, share=False, ratios=(1.7, 1, 1, 1), alt=ALT)
def draw(one, *rest):
    one.path([(z.real, z.imag) for z in K], color="accent", width=0.6)
    for k, c in enumerate(rest, 1):
        s = 4.0 ** -k
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.4, closed=True)
        for x, y in corners(k):
            c.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent", k=0.25)
