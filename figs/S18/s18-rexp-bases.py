"""S18, Chapter 3, fig:rexp-bases (04-rexp-bases.md).

y = b^x for b = 3, 2, 1, 1/2, 1/3 on -2.2 <= x <= 2.2, cut at y = 6. All pass through (0, 1); b and 1/b are mirror
images in the y-axis.
"""
import math

from mhb.figlib import FULL, figure

BASES = [3, 2, 1, 1 / 2, 1 / 3]
assert all(abs(b ** 0 - 1) < 1e-12 for b in BASES)
assert all(abs((1 / b) ** -x - b ** x) < 1e-12 for b in (2, 3) for x in (-2, -0.7, 0.3, 1.5))
YM = 6.0
X3 = math.log(5.6) / math.log(3)
assert 1.56 < X3 < 1.57


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-rexp-bases", size=(FULL, 2.7), aspect="auto", alt="Five curves through the point (0, 1). The curves y = 3 to the x and y = 2 to the x rise from left to right, 3 to the x the steeper. The horizontal line y = 1 is the case b = 1. The curves for one half and one third fall from left to right and are the mirror images of the curves for 2 and 3.")
def bases(c):
    halo_axes(c, -2.4, 2.4, 0, 6.2, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4, 5, 6])
    c.function(lambda x: 3 ** x, -2.4, X3 + 0.04, n=301, color="ink")
    c.function(lambda x: (1 / 3) ** x, -X3 - 0.04, 2.4, n=301, color="ink")
    c.function(lambda x: 2 ** x, -2.4, 2.4, n=301, color="accent")
    c.function(lambda x: 0.5 ** x, -2.4, 2.4, n=301, color="accent")
    c.segment((-2.4, 1), (2.4, 1), color="muted")
    c.point((0, 1), color="ink")
    c.label((X3, 5.6), "3^x", pos="left", color="ink")
    c.label((-X3, 5.6), r"\left(\tfrac{1}{3}\right)^x", pos="right", color="ink")
    c.label((2.4, 2 ** 2.4), "2^x", pos="right", color="accent")
    c.label((-2.4, 2 ** 2.4), r"\left(\tfrac{1}{2}\right)^x", pos="left", color="accent")
    c.label((2.4, 1), "1^x", pos="right", color="muted")
