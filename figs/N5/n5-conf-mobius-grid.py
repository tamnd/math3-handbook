"""N5, Chapter 9, fig:conf-mobius-grid.

The grid of the lines x = k/4 and y = k/4, -4 <= k <= 4, in [-1, 1]^2, and its image under T(z) = (z + 1)/(z - 2).
Each grid line goes to an arc of a circle through T(infinity) = 1, except the line y = 0 through the pole 2, which
goes to a segment of the real axis. The images of horizontal and vertical lines meet at right angles.

The method: the program fits a circle through three image points of each grid line, checks that the other image
points and the point 1 lie on it, and checks the right angle at the image of one crossing.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def T(z):
    return (z + 1) / (z - 2)


def circle3(p, q, r):
    a = 2 * ((q - p).real * (r - p).imag - (q - p).imag * (r - p).real)
    bq, br = abs(q) ** 2 - abs(p) ** 2, abs(r) ** 2 - abs(p) ** 2
    cx = (bq * (r - p).imag - br * (q - p).imag) / a
    cy = (br * (q - p).real - bq * (r - p).real) / a
    c = complex(cx, cy)
    return c, abs(p - c)


S = [-1 + 2 * k / 100 for k in range(101)]
LINES = [[complex(k / 4, s) for s in S] for k in range(-4, 5)] + [[complex(s, k / 4) for s in S] for k in range(-4, 5)]
for line in LINES:
    w = [T(z) for z in line]
    if all(abs(z.imag) < 1e-12 for z in line):
        assert all(abs(x.imag) < 1e-12 for x in w)
        continue
    c, r = circle3(w[0], w[50], w[100])
    assert all(abs(abs(x - c) - r) < 1e-9 for x in w) and abs(abs(1 - c) - r) < 1e-9
z0, h = 0.5 + 0.25j, 1e-6
d1 = (T(z0 + h) - T(z0 - h)) / (2 * h)
d2 = (T(z0 + 1j * h) - T(z0 - 1j * h)) / (2 * h)
assert abs(abs(cmath.phase(d2 / d1)) - math.pi / 2) < 1e-6

ALT = ("Left: a square grid of 9 vertical and 9 horizontal lines in the square from -1 to 1. Right: its image under "
       "(z + 1)/(z - 2), a curved grid of circular arcs that all bend towards the point 1, with right angles at the "
       "crossings.")


@figure("n5-conf-mobius-grid", size=(FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def grid(a, b):
    a.view(-1.35, 1.55, -1.3, 1.55)
    a.axes(-1.15, 1.15, -1.15, 1.15, xlabel="x", ylabel="y", xticks=[], yticks=[], zero="")
    for k, line in enumerate(LINES):
        a.curve([(z.real, z.imag) for z in line], color="accent" if k < 9 else "ink", width=0.7)
    a.caption = "a square grid"
    b.view(-2.3, 0.45, -1.6, 1.6)
    for k, line in enumerate(LINES):
        b.curve([(T(z).real, T(z).imag) for z in line], color="accent" if k < 9 else "ink", width=0.7)
    b.point((T(-1).real, 0), label="0", pos="above right")
    b.point((T(1).real, 0), label="-2", pos="above left")
    b.caption = "its image under $T$"
