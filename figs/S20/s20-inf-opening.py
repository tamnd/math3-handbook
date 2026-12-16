"""S20, Chapter 10, fig:inf-opening (index.md).

A unit square drawn 4 by 4. It is cut in half by a vertical line, the right half in half by a horizontal line, and so on,
cutting the rest in turn vertically and horizontally. The pieces 1/2, 1/4, ..., 1/64 are shaded from dark to light,
and the last rest, of area 1/64, is left white.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

L = 4.0
NAMES = [r"\frac12", r"\frac14", r"\frac18", r"\frac1{16}", r"\frac1{32}", r"\frac1{64}"]


def pieces(n):
    """The rectangles (x0, y0, x1, y1) of the first n pieces, and the rectangle that is left."""
    x0, y0, x1, y1 = F(0), F(0), F(1), F(1)
    out = []
    for i in range(n):
        if i % 2 == 0:                      # cut the rest by a vertical line, keep the left half as the piece
            xm = (x0 + x1) / 2
            out.append((x0, y0, xm, y1))
            x0 = xm
        else:                               # cut by a horizontal line, the bottom half is the piece
            ym = (y0 + y1) / 2
            out.append((x0, y0, x1, ym))
            y0 = ym
    return out, (x0, y0, x1, y1)


PIECES, REST = pieces(6)
areas = [(b[2] - b[0]) * (b[3] - b[1]) for b in PIECES]
assert areas == [F(1, 2 ** k) for k in range(1, 7)]
assert (REST[2] - REST[0]) * (REST[3] - REST[1]) == F(1, 64)


@figure("s20-inf-opening", size=(FULL * 0.4, 2.2), alt="A square of area 1. The left half is dark. The right half is cut in two, and its lower part, one quarter, is shaded lighter. The rest is cut again and again, giving pieces of one eighth, one sixteenth, one thirty-second and one sixty-fourth, each lighter than the one before. A small white square is left in the top right corner.")
def opening(c):
    for i, (x0, y0, x1, y1) in enumerate(PIECES):
        p = [(float(x0) * L, float(y0) * L), (float(x1) * L, float(y0) * L),
             (float(x1) * L, float(y1) * L), (float(x0) * L, float(y1) * L)]
        c.region(p, color="accent", k=0.25 + 0.12 * i, edge="ink")
        cx, cy = float(x0 + x1) / 2 * L, float(y0 + y1) / 2 * L
        if i < 4:
            c.label((cx, cy), NAMES[i], pos="center", size="footnotesize" if i < 3 else "scriptsize",
                    color="white" if i < 2 else "ink")
    x0, y0, x1, y1 = (float(v) * L for v in REST)
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="white", k=1.0, edge="ink")
