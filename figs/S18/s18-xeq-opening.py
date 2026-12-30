"""S18, Chapter 9, fig:xeq-opening (index.md).

y = 3 * 2^x and the line y = 50. They meet at x = log2(50/3) ~ 4.059; the points at x = 4 (48) and x = 5 (96) lie
below and above the line.
"""
import math

from mhb.figlib import FULL, figure

XS = math.log2(50 / 3)
assert abs(XS - 4.059) < 1e-3 and abs(3 * 2 ** XS - 50) < 1e-9
assert 3 * 2 ** 4 == 48 < 50 < 96 == 3 * 2 ** 5
XE = math.log2(100 / 3)
assert 5 < XE < 5.6


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-xeq-opening", size=(FULL * 0.8, 2.6), aspect="auto", alt="A rising curve y = 3 times 2 to the x, starting near the x-axis on the left. A horizontal line at height 50 meets it once, at x about 4.059. The point (4, 48) is a little below the line, and the point (5, 96) is far above it.")
def opening(c):
    halo_axes(c, -1, 5.6, 0, 100, xticks=[1, 2, 3, 4, 5], yticks=[25, 50, 75])
    c.function(lambda x: 3 * 2 ** x, -1, XE, n=201, color="accent")
    c.segment((-1, 50), (5.6, 50), color="muted", dash="dashed")
    c.label((5.6, 50), "y = 50", pos="above left", color="muted")
    c.point((4, 48), color="ink", label="(4, 48)", pos="below right")
    c.point((5, 96), color="ink", label="(5, 96)", pos="left")
    c.point((XS, 50), color="accent", hollow=True)
    c.segment((XS, 0), (XS, 50), color="light", dash="dotted")
    c.label((XS, 0), r"4.059", pos="above left", size="footnotesize", color="accent")
    c.label((2, 12), r"y = 3 \cdot 2^x", pos="above left", color="accent")
