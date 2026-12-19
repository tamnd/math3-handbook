"""S18, Chapter 7, fig:logd-mirror (04-logd-graphs.md).

y = 2^x and y = log2 x are mirror images in y = x. (0, 1), (1, 2), (2, 4) match (1, 0), (2, 1), (4, 2).
"""
import math

from mhb.figlib import FULL, figure

PTS = [(0, 1), (1, 2), (2, 4)]
assert all(2 ** a == b and math.log2(b) == a for a, b in PTS)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logd-mirror", size=(FULL * 0.6, 2.5), aspect="equal", alt="Square axes from -3 to 5. The curve y = 2 to the x rises from near the negative x-axis through (0, 1), (1, 2) and (2, 4). The curve y = log base 2 of x rises from near the negative y-axis through (1, 0), (2, 1) and (4, 2). A dashed line y = x lies between them, and thin dotted segments join each point to its mirror image.")
def fig(c):
    halo_axes(c, -3, 5, -3, 5, xticks=[-2, 1, 2, 4], yticks=[-2, 1, 2, 4])
    c.function(lambda x: x, -3, 5, color="muted", dash="dashed")
    c.function(lambda x: 2 ** x, -3, math.log2(5), color="accent")
    c.function(math.log2, 2 ** -3, 5, n=400, color="ink")
    for a, b in PTS:
        c.segment((a, b), (b, a), color="light", dash="dotted")
        c.point((a, b), color="accent")
        c.point((b, a), color="ink")
    c.label((1.9, 4), r"y = 2^x", pos="left", color="accent", size="footnotesize")
    c.label((3.2, math.log2(3.2)), r"y = \log_2 x", pos="below right", size="footnotesize")
    c.label((4.6, 4.6), r"y = x", pos="below right", color="muted", size="footnotesize")
