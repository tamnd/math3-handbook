"""D11, Chapter 8, fig:tile-integer-side. The checkerboard of half units in the proof of the integer side theorem.

The plane is coloured by squares of side 1/2, dark when the sum of the two indices is even; the square at the
origin is dark. A rectangle with a side of integer length covers as much dark area as light area. Left: a 3.5 by 3
rectangle tiled by six rectangles, each with an integer side. Right: a rectangle of 1.75 by 1.25 with its corner at
the origin; the parts of integer width or height are balanced, and the corner piece of 0.75 by 0.25 has more dark
area than light. The method: the program computes the dark area minus the light area of each rectangle exactly, by
the product of the integrals of g(x) = (-1)^floor(2x), and checks that it is 0 for each tile and for the big
rectangle, that each tile has an integer side, that the tiles fill the big rectangle, and that the corner of the
right panel gives 1/16.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint


def g_integral(a, b):
    """The integral of g(x) = (-1)^floor(2x) from a to b, for a <= b, in fractions."""
    total, x = Fr(0), a
    while x < b:
        nxt = min(b, Fr(math.floor(2 * x) + 1, 2))
        total += (nxt - x) * (1 if math.floor(2 * x) % 2 == 0 else -1)
        x = nxt
    return total


def balance(r):
    x0, x1, y0, y1 = r
    return g_integral(x0, x1) * g_integral(y0, y1)


h = Fr(1, 2)
W, H = Fr(7, 2), Fr(3)
TILES = [(0, 1, 0, 3 * h), (0, 1, 3 * h, 3), (1, 5 * h, 0, 1), (1, 5 * h, 1, 3), (5 * h, 7 * h, 0, h),
         (5 * h, 7 * h, h, 3)]
TILES = [tuple(Fr(v) for v in t) for t in TILES]
for t in TILES:
    assert (t[1] - t[0]).denominator == 1 or (t[3] - t[2]).denominator == 1
    assert balance(t) == 0
assert sum((t[1] - t[0]) * (t[3] - t[2]) for t in TILES) == W * H
for i, s in enumerate(TILES):
    for t in TILES[:i]:
        assert min(s[1], t[1]) <= max(s[0], t[0]) or min(s[3], t[3]) <= max(s[2], t[2])
assert balance((0, W, 0, H)) == 0
A, B = Fr(7, 4), Fr(5, 4)
assert balance((0, A, 0, B)) == Fr(1, 16) == balance((1, A, 1, B))

S = 0.55
ALT = ("Two pictures on a checkerboard of small squares of side one half. Left: a rectangle of width 3.5 and height 3, "
       "cut into six rectangles with heavy outlines; each has a width or a height that is a whole number. Right: a "
       "rectangle of width 1.75 and height 1.25 with its lower left corner at the origin. Heavy lines cut off a "
       "strip of width 1 and a strip of height 1, and the small corner piece in the upper right has a coloured outline; its dark area exceeds its light area by 1/16.")


def checker(c, nx, ny, s=S):
    for i in range(nx):
        for j in range(ny):
            x, y = i * s / 2, j * s / 2
            c.polygon([(x, y), (x + s / 2, y), (x + s / 2, y + s / 2), (x, y + s / 2)], color="light", width=0.3,
                      fill=tint("accent", 0.6) if (i + j) % 2 == 0 else "white")


def rect(c, r, s=S, **kw):
    x0, x1, y0, y1 = (float(v) * s for v in r)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


@figure("d11-tile-integer-side", size=(FULL, 2.2), panels=2, alt=ALT)
def integer_side(left, right):
    checker(left, 7, 6)
    for t in TILES:
        rect(left, t, color="ink", width=1.4)
    left.label((float(W) * S / 2, -0.05), r"3.5", pos="below", size="footnotesize")
    left.label((-0.05, float(H) * S / 2), r"3", pos="left", size="footnotesize")
    t = 0.85
    checker(right, 4, 3, t)
    rect(right, (0, A, 0, B), t, color="ink", width=1.4)
    right.segment((t, 0), (t, float(B) * t), color="ink", width=1.4)
    right.segment((t, t), (float(A) * t, t), color="ink", width=1.4)
    rect(right, (1, A, 1, B), t, color="accent", width=1.8)
    right.point((0, 0), label="(0, 0)", pos="below left", size="footnotesize")
    right.label((float(A) * t / 2, -0.05), r"1.75", pos="below", size="footnotesize")
    right.label((2 * t + 0.05, float(B) * t / 2), r"1.25", pos="right", size="footnotesize")
    right.label((2 * t + 0.05, 1.12 * t), r"\text{corner: } \tfrac{1}{16}", pos="right", size="footnotesize")
