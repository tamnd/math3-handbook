"""S15, Chapter 9, fig:par-vertex-form (02-par-shifts.md).

The graph of y = 2(x - 1)^2 - 3 with its vertex (1, -3), the dashed axis x = 1, the mirror points (0, -1) and (2, -1),
and the x-intercepts 1 - sqrt(1.5) and 1 + sqrt(1.5).
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x: 2 * (x - 1) ** 2 - 3
R = sqrt(1.5)
assert abs(f(1 + R)) < 1e-12 and f(0) == f(2) == -1


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-vertex-form", size=(WIDE, 2.8), aspect="auto", alt="An upward U-shaped curve with its lowest point at (1, -3) and a dashed vertical line through it. Two marked points at height -1 lie on the two sides of the line at the same distance. The curve crosses the x-axis a little left of 0 and a little right of 2.")
def vform(c):
    # The curve runs through the corner below left of the origin, so there is no "0" label there.
    halo_axes(c, -1.6, 5.2, -3.8, 5.3, xticks=[-1, 1, 2, 3], yticks=[-3, 2, 4], grid=True, zero="")
    c.segment((1, -3.6), (1, 5.1), color="muted", dash="dashed")
    c.function(f, -1, 3, color="ink")
    c.point((1, -3), "(1, -3)", pos="below right", color="accent")
    c.point((0, -1), "(0, -1)", pos="below left", color="ink")
    c.point((2, -1), "(2, -1)", pos="right", color="ink")
    c.point((1 - R, 0), color="accent")
    c.point((1 + R, 0), color="accent")
    c.label((1, 4.6), "x = 1", pos="right", size="footnotesize", color="muted")
    c.label((2.9, 3.0), "y = 2(x - 1)^2 - 3", pos="right", size="footnotesize")
