"""N16, Chapter 1, fig:mps-baker. The left half of the square and its first two images under the baker's map.

The map is B(x, y) = (2x mod 1, (y + floor 2x) / 2). The program maps the rectangles with fractions, and asserts that
the image of the left half is the lower half, that the second image is two strips of height 1/4, that the areas stay
1/2, and that single points of the shaded set go to the shaded set.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def baker(x, y):
    e = int(2 * x)
    return 2 * x - e, (y + e) / 2


def image(rects):
    """The image of a union of rectangles (x0, x1, y0, y1), cut at x = 1/2."""
    out = []
    for x0, x1, y0, y1 in rects:
        for e in (0, 1):
            a, b = max(x0, Fr(e, 2)), min(x1, Fr(e + 1, 2))
            if a < b:
                out.append((2 * a - e, 2 * b - e, (y0 + e) / 2, (y1 + e) / 2))
    return out


O, H, Q = Fr(1), Fr(1, 2), Fr(1, 4)
SETS = [[(0 * O, H, 0 * O, O)]]
SETS += [image(SETS[0])]
SETS += [image(SETS[1])]
assert SETS[1] == [(0, 1, 0, H)] and SETS[2] == [(0, 1, 0, Q), (0, 1, H, 3 * Q)]
assert all(sum((b - a) * (d - c) for a, b, c, d in s) == H for s in SETS)


def member(s, p):
    return any(a <= p[0] < b and c <= p[1] < d for a, b, c, d in s)


for i in range(16):
    for j in range(16):
        p = (Fr(i, 16), Fr(j, 16))
        assert member(SETS[0], p) == member(SETS[1], baker(*p)) == member(SETS[2], baker(*baker(*p)))

ALT = ("Three unit squares joined by arrows. In the first the left half is shaded, in the second the lower half, and "
       "in the third two horizontal strips of height one quarter.")


@figure("n16-mps-baker", size=(FULL * 0.95, 1.6), alt=ALT)
def bakers(c):
    for n, s in enumerate(SETS):
        x0 = 1.5 * n
        for a, b, lo, hi in s:
            a, b, lo, hi = (float(v) for v in (a, b, lo, hi))
            c.region([(x0 + a, lo), (x0 + b, lo), (x0 + b, hi), (x0 + a, hi)], color="accent", k=0.6)
        c.polygon([(x0, 0), (x0 + 1, 0), (x0 + 1, 1), (x0, 1)], color="ink", width=0.9)
        for t in (0, 1):
            c.label((x0 + t, 0), str(t), pos="below", size="scriptsize")
        if n < 2:
            c.arrow((x0 + 1.1, 0.5), (x0 + 1.4, 0.5), color="ink", width=0.9)
            c.label((x0 + 1.25, 0.54), "B", pos="above", size="footnotesize")
    c.segment((0.5, 0), (0.5, 1), color="ink", width=0.6, dash="dashed")
    c.segment((2.0, 0), (2.0, 1), color="ink", width=0.6, dash="dashed")
