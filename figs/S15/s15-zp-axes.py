"""S15, Chapter 6, fig:zp-axes (01-zp-property.md, thm:zp-zero-product).

The points (x, y) of the plane with xy = 0 are the points of the two axes: x = 0 or y = 0. In the four quadrants the
product xy is positive or negative, and never 0. The program checks the sign of xy at the centre of each quadrant
and that the marked points have xy = 0.
"""

from mhb.figlib import HALF, figure, style

R = 3.2
marked = [(2, 0), (-3, 0), (0, 1.5), (0, -2.5)]
assert all(x * y == 0 for x, y in marked)
signs = {(1, 1): "+", (-1, 1): "-", (-1, -1): "+", (1, -1): "-"}
assert all((sx * sy > 0) == (s == "+") for (sx, sy), s in signs.items())


@figure("s15-zp-axes", size=(HALF, 2.5), alt="The coordinate plane. Both axes are drawn thick in the accent colour: they are the points where the product xy is 0. The quadrants are marked xy > 0 at the top right and bottom left, and xy < 0 at the top left and bottom right.")
def axes(c):
    c.segment((-R, 0), (R, 0), color="accent", width=style.CURVE, arrow="->")
    c.segment((0, -R), (0, R), color="accent", width=style.CURVE, arrow="->")
    c.label((R, 0), "x", pos="below left")
    c.label((0, R), "y", pos="below left")
    for (sx, sy), s in signs.items():
        c.label((1.7 * sx, 1.7 * sy), r"xy > 0" if s == "+" else r"xy < 0", pos="center", color="muted")
    for p in marked:
        c.point(p, color="accent")
    c.label((2, 0), "(2, 0)", pos="below", size="footnotesize")
    c.label((0, -2.5), "(0, -2.5)", pos="right", size="footnotesize")
