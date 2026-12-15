"""S15, Chapter 10, fig:mm-wall (05-mm-interval.md).

The area A(x) = x(40 - 2x) of the pen, dashed for all widths and solid on the allowed widths 12 <= x < 20 (the wall
is 16 m long). The vertex (10, 200) is outside the allowed part; the largest allowed area is A(12) = 192.
"""
from mhb.figlib import WIDE, figure

A = lambda x: x * (40 - 2 * x)
assert A(12) == 192 and 40 - 2 * 12 == 16


@figure("s15-mm-wall", size=(WIDE, 2.4), aspect="auto", alt="A dashed downward arch from 0 to 20 with its top at (10, 200). The part from 12 to 20 is solid. The point (12, 192) at the left end of the solid part is marked as the highest allowed point.")
def wall(c):
    c.axes(-1, 22, -15, 235, xlabel="x", ylabel="A", xticks=[5, 10, 12, 20], yticks=[50, 100, 150, 200], grid=True)
    c.function(A, 0, 20, color="muted", dash="dashed")
    c.function(A, 12, 20, color="ink", width=1.3)
    c.point((10, 200), "(10, 200)", pos="above left", color="muted", hollow=True)
    c.point((12, 192), "(12, 192)", pos="above right", color="accent")
    c.point((20, 0), color="ink", hollow=True)
