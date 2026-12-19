"""S15, Chapter 12, fig:sys-lines-origin (02-sys-how-many.md).

The parabola y = x^2 + 1 and the lines y = x (no common point), y = 2x (touches at (1, 2)) and y = 3x (two points,
x = (3 +- sqrt 5)/2), in the series colours.
"""
import math

from mhb.figlib import WIDE, figure

r1, r2 = (3 - math.sqrt(5)) / 2, (3 + math.sqrt(5)) / 2
assert abs(r1 * r1 + 1 - 3 * r1) < 1e-12 and abs(r2 * r2 + 1 - 3 * r2) < 1e-12


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-sys-lines-origin", size=(WIDE, 2.6), aspect="auto", alt="An upward parabola with its vertex at (0, 1) and three lines through the origin. The flattest line passes below the parabola. The middle line touches it at (1, 2). The steepest line cuts it twice.")
def lines(c):
    # All three lines run through the origin, so there is no "0" label there.
    halo_axes(c, -1.8, 3.6, -2, 9.5, xticks=[-1, 1, 2, 3], yticks=[2, 4, 6, 8], grid=True, zero="")
    c.function(lambda x: x * x + 1, -1.7, 2.85, color="ink")
    for k, col, x1 in ((1, "series1", 3.5), (2, "series2", 3.5), (3, "series3", 3.0)):
        c.function(lambda x, k=k: k * x, -0.6, x1, color=col)
        c.label((x1, k * x1), f"y = {k if k > 1 else ''}x", pos="right", size="footnotesize", color=col)
    c.point((1, 2), color="series2")
    # y = 2x leaves (1, 2) to the upper right, close to the label, so the label gets a halo.
    c.label((1, 2), "(1, 2)", pos="right", color="series2", halo=True)
    c.point((r1, 3 * r1), color="series3")
    c.point((r2, 3 * r2), color="series3")
