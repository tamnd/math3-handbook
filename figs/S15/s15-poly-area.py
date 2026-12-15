"""S15, Chapter 3, fig:poly-area.

The area model for (2x + 3)(x + 4), drawn with x = 2: the side 2x + 3 splits into 2x and 3, the side x + 4 into x and
4. Parts 2x^2, 8x, 3x, 12; the two x parts are shaded.
"""
from mhb.figlib import WIDE, figure, style

XV = 2.0
W1, W2 = 2 * XV, 3.0   # horizontal: 2x and 3
H1, H2 = XV, 4.0       # vertical: x and 4
assert (W1 + W2) * (H1 + H2) == 2 * XV ** 2 + 11 * XV + 12


def rect(c, x0, y0, x1, y1, lab, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), lab, pos="center")


@figure("s15-poly-area", size=(WIDE, 2.2), alt="A rectangle split into four parts by one vertical and one horizontal line. The top side is split into 2x and 3, the left side into x and 4. The parts are 2x squared, 3x, 8x and 12; the parts 8x and 3x are shaded.")
def area(c):
    top = H1 + H2
    rect(c, 0, H2, W1, top, "2x^2", 0.95)
    rect(c, W1, H2, W1 + W2, top, "3x", 0.8)
    rect(c, 0, 0, W1, H2, "8x", 0.8)
    rect(c, W1, 0, W1 + W2, H2, "12", 0.95)
    c.brace((0, top + 0.1), (W1, top + 0.1), "2x", size="footnotesize")
    c.brace((W1, top + 0.1), (W1 + W2, top + 0.1), "3", size="footnotesize")
    c.brace((-0.1, H2), (-0.1, top), "x", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, H2), "4", size="footnotesize")
