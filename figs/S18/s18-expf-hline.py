"""S18, Chapter 4, fig:expf-hline (02-expf-properties.md).

y = 2^x with the lines y = 1/2, 3, 6 (each meets it once, at x = -1, log2 3, log2 6) and y = -1 (no meeting).
"""
import math

from mhb.figlib import FULL, figure

LINES = [0.5, 3, 6]
XS = [math.log2(y) for y in LINES]
assert abs(XS[0] + 1) < 1e-12 and abs(XS[1] - 1.585) < 1e-3 and abs(XS[2] - 2.585) < 1e-3


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw, halo=True)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-hline", size=(FULL, 2.2), aspect="auto", alt="The curve y = 2 to the x for x from -3 to 3, and four horizontal lines. The lines y = one half, y = 3 and y = 6 each cross the curve at exactly one marked point. The dashed line y = -1 lies below the x-axis and never meets the curve.")
def hline(c):
    halo_axes(c, -3.2, 3.4, -1.6, 7.0, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 3, 6])
    c.function(lambda x: 2 ** x, -3.2, math.log2(7.0), n=301, color="accent")
    for y, x in zip(LINES, XS):
        c.segment((-3.2, y), (3.4, y), color="muted")
        c.point((x, y), color="ink")
    c.segment((-3.2, -1), (3.4, -1), color="muted", dash="dashed")
    c.label((3.4, 0.5), r"y = \tfrac{1}{2}", pos="right", color="muted")
    c.label((3.4, 3), "y = 3", pos="right", color="muted")
    c.label((3.4, 6), "y = 6", pos="right", color="muted")
    c.label((3.4, -1), "y = -1", pos="right", color="muted")
    c.label((-2.0, 0.3), "y = 2^x", pos="above", color="accent")
