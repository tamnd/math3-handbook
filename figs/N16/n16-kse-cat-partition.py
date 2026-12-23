"""N16, Chapter 8, fig:kse-cat-partition. The joins of the partition into four squares under the cat map.

The unit square is cut with fractions along the lines where a coordinate of x, A x or A^2 x is a multiple of 1/2. The
shade of a piece is the square of the last image. The program asserts that the pieces have the total area 1, that each
shade has the area 1/4, and that the image of a piece lies in one square.
"""

from fractions import Fraction as Fr
from math import floor

from mhb.figlib import FULL, figure

POWERS = [((1, 0), (0, 1)), ((2, 1), (1, 1)), ((5, 3), (3, 2))]


def clip(poly, row, c, sign):
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        dp = sign * (row[0] * p[0] + row[1] * p[1] - c)
        dq = sign * (row[0] * q[0] + row[1] * q[1] - c)
        if dp >= 0:
            out.append(p)
        if dp * dq < 0:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def cell(poly, m):
    """The square of the partition with the image of the center of the piece."""
    n = len(poly)
    x, y = sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n
    return tuple(floor(2 * ((a * x + b * y) % 1)) for a, b in m)


PANELS, PIECES = [], [[(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1), Fr(1)), (Fr(0), Fr(1))]]
for m in POWERS:
    for row in m:
        for k in range(1, 2 * sum(row)):
            cut = [clip(p, row, Fr(k, 2), s) for p in PIECES for s in (-1, 1)]
            PIECES = [p for p in cut if len(p) > 2 and area(p) > 0]
    assert sum(area(p) for p in PIECES) == 1
    share = {}
    for p in PIECES:
        share[cell(p, m)] = share.get(cell(p, m), 0) + area(p)
        for a, b in m:
            v = [2 * (a * x + b * y) for x, y in p]
            assert floor(min(v)) + 1 >= max(v)
    assert len(share) == 4 and set(share.values()) == {Fr(1, 4)}
    PANELS.append([(cell(p, m), p) for p in PIECES])

LOOK = {(0, 0): ("accent", 0.25), (0, 1): ("light", 0.12), (1, 0): ("muted", 0.4), (1, 1): ("accent", 0.75)}
ALT = ("Three unit squares with four shades. The first has four squares. In the second the squares are cut into "
       "triangles and other pieces along sloping lines. In the third the pieces are long and thin, and they run from "
       "the upper left to the lower right.")
NAMES = [r"\xi", r"\xi \vee T^{-1}\xi", r"\xi \vee T^{-1}\xi \vee T^{-2}\xi"]


@figure("n16-kse-cat-partition", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def cat(*canvases):
    for c, pieces, name in zip(canvases, PANELS, NAMES):
        for key, p in pieces:
            c.region([(float(x), float(y)) for x, y in p], color=LOOK[key][0], k=LOOK[key][1], edge="ink", width=0.5)
        c.label((0.5, 1), name, pos="above", size="footnotesize", gap=4)
