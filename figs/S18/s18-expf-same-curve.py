"""S18, Chapter 4, fig:expf-same-curve (03-expf-moving.md).

(a) y = 2^x and y = 2^(x+1) = 2 * 2^x: the point (1, 2) goes left to (0, 2) or up to (1, 4), both on the new curve.
(b) y = 2^x and y = 3 * 2^x, which is 2^x moved left by log2 3 ~ 1.585.
"""
import math

from mhb.figlib import FULL, figure

H = math.log2(3)
assert abs(H - 1.585) < 1e-3
assert all(abs(2 ** (x + 1) - 2 * 2 ** x) < 1e-12 for x in (-2, -0.5, 0.7, 1.9))
assert all(abs(2 ** (x + H) - 3 * 2 ** x) < 1e-9 for x in (-2, -0.5, 0.7))
YM = 8.0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-same-curve", size=(FULL, 2.2), panels=2, aspect="auto", alt="Two graphs. Left: the curve y = 2 to the x and, higher up, the curve y = 2 to the x + 1. From the point (1, 2) on the lower curve one arrow goes one unit to the left and another goes up to twice the height; both arrows end on the upper curve. Right: the curve y = 2 to the x and the curve y = 3 times 2 to the x; an arrow of length about 1.585 goes to the left from the point at height 3 on the lower curve to the point (0, 3) on the upper curve.")
def same(a, b):
    for p in (a, b):
        halo_axes(p, -3.2, 3.2, 0, 8.4, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3, 4, 6, 8])
        p.function(lambda x: 2 ** x, -3.2, 3.0, n=301, color="muted")
    a.function(lambda x: 2 ** (x + 1), -3.2, 2.0, n=301, color="accent")
    a.arrow((1, 2), (0.05, 2), color="ink")
    a.arrow((1, 2), (1, 3.9), color="ink")
    a.point((1, 2), color="ink")
    a.point((0, 2), color="accent")
    a.point((1, 4), color="accent")
    a.label((1.9, 7.4), "2^{x+1}", pos="left", color="accent")
    a.label((3.0, 8), "2^x", pos="left", color="muted")
    a.caption = r"$2^{x+1} = 2 \cdot 2^x$"
    b.function(lambda x: 3 * 2 ** x, -3.2, math.log2(YM / 3), n=301, color="accent")
    b.arrow((H, 3), (0.05, 3), color="ink")
    b.label((0.6 * H, 3), r"\approx 1.585", pos="above", size="footnotesize")
    b.point((H, 3), color="ink")
    b.point((0, 3), color="accent")
    b.label((math.log2(YM / 3), 8), r"3 \cdot 2^x", pos="left", color="accent")
    b.label((3.0, 8), "2^x", pos="left", color="muted")
    b.caption = r"$3 \cdot 2^x = 2^{x + 1.585\ldots}$"
