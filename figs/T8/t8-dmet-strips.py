"""T8, Chapter 11, fig:dmet-strips. The strips of two linear forms on the torus, and their intersection.

The torus is the square [0, 1]^2. The set |x + 2y - k| < 1/8 for integers k is cut to the square with exact fractions, and so is the set for
2x - y. The program checks the measures 1/4, 1/4 and 1/16 of the two sets and of the intersection.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

SQUARE = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1), Fr(1)), (Fr(0), Fr(1))]
W = Fr(1, 8)


def cut(poly, a, b, d):
    """The part of the polygon with a x + b y <= d."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        u, v = d - a * p[0] - b * p[1], d - a * q[0] - b * q[1]
        if u >= 0:
            out.append(p)
        if u * v < 0:
            t = u / (u - v)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def strips(polys, a, b):
    """The parts of the polygons in the strips |a x + b y - k| <= 1/8."""
    out = []
    for poly in polys:
        for k in range(-3, 5):
            got = cut(cut(poly, a, b, k + W), -a, -b, W - k)
            if len(got) > 2 and area(got) > 0:
                out.append(got)
    return out


ONE = strips([SQUARE], 1, 2)
TWO = strips([SQUARE], 2, -1)
BOTH = strips(ONE, 2, -1)
assert sum(map(area, ONE)) == Fr(1, 4) and sum(map(area, TWO)) == Fr(1, 4) and sum(map(area, BOTH)) == Fr(1, 16)

ALT = ("Three squares. In the first, strips that go down to the right cover a quarter of the area. In the second, "
       "steeper strips that go up to the right cover a quarter. The third shows both kinds of strips in pale colors "
       "and, dark, the small rectangles where they cross, a sixteenth of the area.")


@figure("t8-dmet-strips", size=(5.2, 1.95), panels=3, alt=ALT)
def plot(left, middle, right):
    def flat(poly):
        return [(float(x), float(y)) for x, y in poly]

    names = (r"\lVert x + 2y\rVert < \frac18", r"\lVert2x - y\rVert < \frac18", r"\text{both}")
    for c, name in zip((left, middle, right), names):
        c.view(-0.08, 1.08, -0.1, 1.2)
        c.label((0.5, 1.02), name, pos="above", size="footnotesize")
    for c, polys, color in ((left, ONE, "series1"), (middle, TWO, "series2")):
        for poly in polys:
            c.region(flat(poly), color=color, k=0.55)
    for polys, color in ((ONE, "series1"), (TWO, "series2")):
        for poly in polys:
            right.region(flat(poly), color=color, k=0.88)
    for poly in BOTH:
        right.polygon(flat(poly), color=None, fill="ink")
    for c in (left, middle, right):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.5)
