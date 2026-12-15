"""S15, Chapter 6, fig:zp-opening (index.md).

A rectangle whose length is 2 m more than its width, with area 24 m^2. (a) The rectangle with the sides x and x + 2.
(b) The answer x = 4: a 4 by 6 grid of 24 squares of 1 m^2. The program checks x(x + 2) = 24 for x = 4, and that the
other root of x^2 + 2x - 24 = 0 is -6.
"""

from mhb.figlib import FULL, figure, style

X = 4
assert X * (X + 2) == 24
assert (-6) ** 2 + 2 * (-6) - 24 == 0 and X ** 2 + 2 * X - 24 == 0


@figure("s15-zp-opening", size=(FULL, 1.75), panels=2, alt="Two rectangles. The first has the sides x and x + 2 and the area 24 square metres. The second is the same rectangle drawn as a grid of 4 rows and 6 columns of unit squares, 24 squares in all.")
def opening(a, b):
    w, h = X + 2, X
    a.region([(0, 0), (w, 0), (w, h), (0, h)], color="accent", edge="accent")
    a.brace((w, -0.15), (0, -0.15), "x + 2")
    a.brace((-0.15, 0), (-0.15, h), "x")
    a.label((w / 2, h / 2), r"24\ \mathrm{m}^2", pos="center")
    a.caption = "the sides are unknown"
    for i in range(w + 1):
        b.segment((i, 0), (i, h), color="muted", width=style.CONSTR)
    for j in range(h + 1):
        b.segment((0, j), (w, j), color="muted", width=style.CONSTR)
    b.polygon([(0, 0), (w, 0), (w, h), (0, h)], color="accent", width=style.CURVE)
    b.brace((w, -0.15), (0, -0.15), "6")
    b.brace((-0.15, 0), (-0.15, h), "4")
    b.caption = "$x = 4$ gives 24 squares"
