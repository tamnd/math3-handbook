"""S18, Chapter 4, fig:expf-two-points (04-expf-two-points.md).

y = 2 * 3^x through (1, 6) and (3, 54), with (2, 18) between them; the dashed line through the same two points,
y = 24x - 18, is the linear model.
"""
import math

from mhb.figlib import FULL, figure


def f(x):
    return 2 * 3 ** x


assert f(1) == 6 and f(3) == 54 and f(2) == 18


def line(x):
    return 24 * x - 18


assert line(1) == 6 and line(3) == 54
XE = math.log(60 / 2, 3)
assert 3.09 < XE < 3.1


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-two-points", size=(FULL, 2.2), aspect="auto", alt="The rising curve y = 2 times 3 to the x through the marked points (1, 6) and (3, 54), with the point (2, 18) between them. A dashed straight line passes through the same two points; between them it lies above the curve.")
def two_points(c):
    halo_axes(c, -0.6, 3.5, 0, 62, xticks=[1, 2, 3], yticks=[6, 18, 54])
    c.function(f, -0.6, XE, n=301, color="accent")
    c.function(line, 0.75, (60 + 18) / 24, n=2, color="muted", dash="dashed")
    c.point((1, 6), color="ink", label="(1, 6)", pos="above left")
    c.point((3, 54), color="ink", label="(3, 54)", pos="below right")
    c.point((2, 18), color="accent", hollow=True, label="(2, 18)", pos="below right")
    c.label((2.55, 22), r"y = 2 \cdot 3^x", pos="right", color="accent")
    c.label((2.2, 38), r"\text{linear}", pos="left", color="muted")
