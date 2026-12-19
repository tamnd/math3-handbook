"""S18, Chapter 4, fig:expf-table (01-expf-definition.md).

(a) The points (x, 2^x) for x = -3, -2.5, ..., 3. (b) The same points on the curve y = 2^x.
"""
from mhb.figlib import FULL, figure

XS = [k / 2 for k in range(-6, 7)]
assert len(XS) == 13 and XS[0] == -3 and XS[-1] == 3
assert abs(2 ** 0.5 - 1.41421356) < 1e-8 and 2 ** 3 == 8


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-table", size=(FULL, 2.1), panels=2, aspect="auto", alt="Two graphs side by side. Left: thirteen separate dots at the heights 2 to the x for x = -3, -2.5, up to 3, from 0.125 up to 8, rising more and more steeply. Right: the same dots joined by one smooth rising curve, the graph of y = 2 to the x.")
def table(a, b):
    for p in (a, b):
        halo_axes(p, -3.3, 3.3, 0, 8.6, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 4, 8])
    for x in XS:
        a.point((x, 2 ** x), color="accent")
    a.caption = "whole numbers and halves"
    b.function(lambda x: 2 ** x, -3.3, 3.08, n=301, color="accent")
    for x in XS:
        b.point((x, 2 ** x), color="ink", r=1.3)
    b.label((-2.2, 1.3), "y = 2^x", pos="above", color="accent")
    b.caption = "the whole curve"
