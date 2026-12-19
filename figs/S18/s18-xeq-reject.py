"""S18, Chapter 9, fig:xeq-reject (03-xeq-quadratic.md).

u = 3^x meets u = 3 at x = 1 and never meets u = -2, since 3^x > 0.
"""
import math

from mhb.figlib import FULL, figure

assert 9 ** 1 - 3 ** 1 - 6 == 0 and (-2) ** 2 - (-2) - 6 == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-xeq-reject", size=(FULL * 0.6, 2.1), aspect="auto", alt="The rising curve u = 3 to the x, which stays above the x-axis. A dashed line at u = 3 meets it at x = 1. A dashed line at u = -2, below the axis, never meets the curve.")
def reject(c):
    halo_axes(c, -2.5, 1.8, -3, 5, ylabel="u", xticks=[1], yticks=())
    c.function(lambda x: 3 ** x, -2.5, math.log(4.8, 3), n=201, color="series1")
    c.segment((-2.5, 3), (1.8, 3), color="muted", dash="dashed")
    c.segment((-2.5, -2), (1.8, -2), color="series2", dash="dashed")
    c.point((1, 3), color="ink", label="x = 1", pos="above left")
    c.label((1.8, -2), r"\text{no point on } u = -2", pos="above left", color="series2", size="footnotesize",
            halo=True)  # the longer vi text crosses the u-axis
    c.label((-2.5, 3), "u = 3", pos="above right", color="muted", size="footnotesize")
    c.label((math.log(4.8, 3), 4.8), "3^x", pos="right", color="series1")
