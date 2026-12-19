"""S18, Chapter 4, fig:expf-sketch (03-expf-moving.md).

The three moves from y = 2^x to y = 3 - 2^(x-1): (a) shift right by 1, (b) mirror in the x-axis, (c) shift up by 3,
with the asymptote y = 3, the intercept (0, 5/2) and the zero 1 + log2 3 ~ 2.585.
"""
import math

from mhb.figlib import FULL, figure

Z = 1 + math.log2(3)
assert abs(Z - 2.585) < 1e-3 and abs(3 - 2 ** (Z - 1)) < 1e-12
assert 3 - 2 ** -1 == 2.5
YM = 4.5
X1 = 1 + math.log2(YM)      # where 2^(x-1) reaches 4.5
X2 = 1 + math.log2(3 + YM)  # where 3 - 2^(x-1) reaches -4.5
assert X1 < 4 and X2 < 4


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-sketch", size=(FULL, 2.1), panels=3, aspect="auto", alt="Three graphs in a row. First: the curve y = 2 to the x and the same curve moved one unit to the right. Second: that curve mirrored in the x-axis, so it lies below the axis and falls to the right. Third: the mirrored curve moved 3 up; it approaches the dashed line y = 3 on the left, crosses the y-axis at 5/2 and the x-axis near 2.585, and falls steeply on the right.")
def sketch(a, b, c):
    for p in (a, b, c):
        halo_axes(p, -3.2, 4.0, -4.8, 4.8, xticks=[-2, 2], yticks=[-4, -2, 2, 4] if p is not c else [-4, -2, 4])
    a.function(lambda x: 2 ** x, -3.2, math.log2(YM), n=201, color="muted")
    a.function(lambda x: 2 ** (x - 1), -3.2, X1, n=201, color="accent")
    a.label((X1, YM), "2^{x-1}", pos="right", color="accent")
    a.label((math.log2(YM), YM), "2^x", pos="left", color="muted")
    a.caption = "move right by 1"
    b.function(lambda x: 2 ** (x - 1), -3.2, X1, n=201, color="light")
    b.function(lambda x: -2 ** (x - 1), -3.2, X1, n=201, color="accent")
    b.label((X1, -YM), "-2^{x-1}", pos="right", color="accent")
    b.caption = "mirror in the $x$-axis"
    c.segment((-3.2, 3), (4.0, 3), color="muted", dash="dashed")
    c.function(lambda x: 3 - 2 ** (x - 1), -3.2, X2, n=201, color="accent")
    c.point((0, 2.5), color="ink", label=r"\tfrac{5}{2}", pos="below left")
    c.point((Z, 0), color="ink", label=r"2.585", pos="above right")
    c.label((-3.2, 3), "y = 3", pos="above right", color="muted")
    c.caption = "move up by 3"
