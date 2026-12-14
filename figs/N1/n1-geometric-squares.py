"""N1, Chapter 4, fig:ser-geometric-squares. The series 1/2 + 1/4 + 1/8 + ... fills the unit square.

Each piece is half of what is left of the square: the left half, then the lower half of the right half, and so on,
cutting across and then down in turn. After n pieces the part left over is a rectangle of area 1/2^n. The program
builds the rectangles, checks that their areas are 1/2, 1/4, ... and that the leftover after n pieces is 1/2^n.
"""

from fractions import Fraction

from mhb.figlib import HALF, figure

PIECES = 8
LABELED = 5


def pieces(n):
    """The rectangles (x0, y0, x1, y1) of the first n pieces, and the rectangle that is left."""
    x0, y0, x1, y1 = Fraction(0), Fraction(0), Fraction(1), Fraction(1)
    out = []
    for k in range(n):
        if k % 2 == 0:              # cut the rest in a left and a right half; the left half is the piece
            xm = (x0 + x1) / 2
            out.append((x0, y0, xm, y1))
            x0 = xm
        else:                       # cut the rest in a lower and an upper half; the upper half is the piece
            ym = (y0 + y1) / 2
            out.append((x0, ym, x1, y1))
            y1 = ym
    return out, (x0, y0, x1, y1)


RECTS, REST = pieces(PIECES)
for k, (a, b, c, d) in enumerate(RECTS, 1):
    assert (c - a) * (d - b) == Fraction(1, 2 ** k)
assert (REST[2] - REST[0]) * (REST[3] - REST[1]) == Fraction(1, 2 ** PIECES)
NAMES = [r"\tfrac{1}{2}", r"\tfrac{1}{4}", r"\tfrac{1}{8}", r"\tfrac{1}{16}", r"\tfrac{1}{32}"]


@figure("n1-geometric-squares", size=(HALF, 2.3), alt="A unit square cut into a half, a quarter, an eighth and so on.")
def geometric_squares(c):
    for k, (a, b, cc, d) in enumerate(RECTS):
        box = [(a, b), (cc, b), (cc, d), (a, d)]
        box = [(float(x), float(y)) for x, y in box]
        c.region(box, k=0.92 - 0.1 * (k % 2), edge="ink", width=0.5)
        if k < LABELED:
            c.label(((float(a) + float(cc)) / 2, (float(b) + float(d)) / 2), NAMES[k], pos="center",
                    size="small" if k < 3 else "scriptsize")
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], width=0.8)
    c.label((0.5, 0), "1", pos="below", size="footnotesize")
    c.label((0, 0.5), "1", pos="left", size="footnotesize")
