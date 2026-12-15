"""S15, Chapter 6, fig:zp-paths (04-zp-problems.md).

A field of 20 m by 15 m with two straight paths of width x across it, one parallel to each side. (a) The four planted
pieces. (b) Push the pieces together: they fill a rectangle (20 - x) by (15 - x). With the planted area 234 m^2 the
equation is (20 - x)(15 - x) = 234, and x = 2. The program checks the areas for x = 2 and the root 33 that does not fit.
"""

from mhb.figlib import FULL, figure, style

L, B, X = 20, 15, 2
PX, PY = 7, 6     # the paths start 7 m from the left side and 6 m from the bottom side
assert (L - X) * (B - X) == 234
assert X ** 2 - 35 * X + 66 == 0 and 33 ** 2 - 35 * 33 + 66 == 0
pieces = [(0, 0, PX, PY), (PX + X, 0, L, PY), (0, PY + X, PX, B), (PX + X, PY + X, L, B)]
assert sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in pieces) == (L - X) * (B - X)


def rect(c, x0, y0, x1, y1, **kw):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


@figure("s15-zp-paths", size=(FULL, 1.9), panels=2, alt="Two panels. In the first, a rectangular field of 20 by 15 metres is crossed by a vertical path and a horizontal path, each of width x; the four planted pieces are shaded. In the second, the four pieces are pushed together into one shaded rectangle with the sides 20 - x and 15 - x.")
def paths(a, b):
    a.polygon([(0, 0), (L, 0), (L, B), (0, B)], color="ink")
    for x0, y0, x1, y1 in pieces:
        rect(a, x0, y0, x1, y1, color="accent", edge="accent")
    a.brace((L, -0.5), (0, -0.5), "20")
    a.brace((-0.5, 0), (-0.5, B), "15")
    a.brace((PX, B + 0.5), (PX + X, B + 0.5), "x")
    a.brace((L + 0.5, PY + X), (L + 0.5, PY), "x")
    a.caption = "two paths across the field"
    rect(b, 0, 0, L - X, B - X, color="accent", edge="accent")
    b.segment((PX, 0), (PX, B - X), color="accent", width=style.CONSTR)
    b.segment((0, PY), (L - X, PY), color="accent", width=style.CONSTR)
    b.polygon([(0, 0), (L, 0), (L, B), (0, B)], color="muted", width=style.CONSTR, dash="dashed")
    b.brace((L - X, -0.5), (0, -0.5), "20 - x")
    b.brace((-0.5, 0), (-0.5, B - X), "15 - x")
    b.caption = "the pieces pushed together"
