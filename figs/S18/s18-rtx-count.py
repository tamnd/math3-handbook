"""S18, Chapter 2, fig:rtx-count (02-rtx-nth-roots.md).

y = x^4 with the lines y = 2 (two meeting points, x = ±2^(1/4)), y = 0 (one, x = 0) and y = -1 (none).
"""
from mhb.figlib import FULL, figure

R = 2 ** 0.25
assert abs(R ** 4 - 2) < 1e-12 and 1.18 < R < 1.19


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-rtx-count", size=(FULL, 2.4), aspect="auto", alt="The curve y = x to the fourth. The line y = 2 meets it twice, the x-axis meets it once at the origin, and the line y = -1 does not meet it.")
def count(c):
    halo_axes(c, -1.6, 1.6, -1.6, 3.2, xticks=[-1, 1], yticks=[-1, 1, 2])
    c.function(lambda x: x ** 4, -1.3, 1.3, ymax=3.0, color="accent")
    c.segment((-1.55, 2), (2.2, 2), color="muted", dash="dashed")
    c.segment((-1.55, -1), (2.2, -1), color="muted", dash="dashed")
    c.points([(R, 2), (-R, 2)], color="ink")
    c.point((0, 0), color="ink")
    c.label((2.25, 2), r"y = 2:\ \text{two}", pos="right", color="muted")
    c.label((2.25, 0), r"y = 0:\ \text{one}", pos="right", color="muted")
    c.label((2.25, -1), r"y = -1:\ \text{none}", pos="right", color="muted")
    c.label((1.3, 2.9), "y = x^4", pos="left", color="accent")
