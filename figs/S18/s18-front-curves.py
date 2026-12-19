"""S18, front matter, fig:s18-front-curves (01-s18-how-to-use.md).

(a) y = 2^x with the points (0, 1), (1, 2), (2, 4), (3, 8) and the doubling steps. (b) y = 2^x, the mirror line
y = x and y = log_2 x, with the point (10, log_2 10) and its mirror point (log_2 10, 10).
"""
import math

from mhb.figlib import FULL, figure

L10 = math.log2(10)
assert abs(2 ** L10 - 10) < 1e-12 and 3.32 < L10 < 3.33
pts = [(k, 2 ** k) for k in range(4)]
assert pts == [(0, 1), (1, 2), (2, 4), (3, 8)]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-front-curves", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt="Left: the rising curve y = 2 to the x through the points (0, 1), (1, 2), (2, 4) and (3, 8), with a step of 1 to the right and a step up to double the height at each point. Right: the same curve, the dashed line y = x, and the curve y = log base 2 of x, its mirror image in the line; the point (10, 3.32) on the log curve is marked.")
def curves(a, b):
    halo_axes(a, -3, 3.6, -0.5, 10.5, xticks=[-2, -1, 1, 2, 3], yticks=[2, 4, 6, 8, 10])
    a.function(lambda x: 2 ** x, -3, math.log2(10.5), n=301, color="accent")
    for (x, y) in pts[:-1]:
        a.segment((x, y), (x + 1, y), color="muted", dash="dashed")
        a.arrow((x + 1, y), (x + 1, 2 * y), color="ink")
    a.points(pts, labels=["1", "2", "4", "8"], pos=["above left", "above left", "above left", "left"], color="ink")
    a.label((3.1, 9.6), "y = 2^x", pos="left", color="accent")
    a.caption = "doubling at each step"
    halo_axes(b, -1.8, 10.8, -1.8, 10.8, xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6, 8, 10])
    b.function(lambda x: 2 ** x, -1.8, math.log2(10.8), n=301, color="muted")
    b.segment((-1.8, -1.8), (10.6, 10.6), color="muted", dash="dashed")
    b.function(lambda x: math.log2(x), 2 ** -1.8, 10.8, n=401, color="accent")
    b.point((10, L10), color="accent")
    b.point((L10, 10), color="muted")
    b.segment((10, 0), (10, L10), color="accent", dash="dotted")
    b.label((10, L10), r"(10,\ \log_2 10)", pos="above left", color="accent")
    b.label((3.4, 9.0), "y = 2^x", pos="right", color="muted")
    b.label((10.4, 10.4), "y = x", pos="below right", color="muted")
    b.caption = "the mirror image: $y = \\log_2 x$"
