"""S15, Chapter 11, fig:vieta-swap (03-vieta-symmetric.md).

The line x + y = 5 and the curve xy = 3 (two branches) meet at (r, s) and (s, r) with r, s = (5 +- sqrt 13)/2,
mirror images in the dashed line y = x.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

r, s = (5 + sqrt(13)) / 2, (5 - sqrt(13)) / 2
assert abs(r + s - 5) < 1e-12 and abs(r * s - 3) < 1e-12


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-vieta-swap", size=(WIDE, 2.6), alt="A falling straight line x + y = 5 and a curve x y = 3 with one branch in the upper right and one in the lower left. The line meets the upper branch at two points, (r, s) and (s, r), which lie symmetrically about the dashed diagonal line y = x.")
def swap(c):
    # The line y = x runs below left of the origin, so the label 0 sits below right of it.
    halo_axes(c, -3.2, 6.3, -3.2, 6.3, xticks=[-2, 2, 4], yticks=[-2, 2, 4], grid=True, zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    c.segment((-3, -3), (6, 6), color="muted", dash="dashed")
    c.function(lambda x: 5 - x, -1.2, 6.2, color="ink")
    c.function(lambda x: 3 / x, 0.48, 6.2, color="accent")
    c.function(lambda x: 3 / x, -3.2, -0.94, color="accent")
    c.point((r, s), "(r, s)", pos="above right", color="ink")
    c.point((s, r), "(s, r)", pos="above right", color="ink")
    c.label((-1.2, 6.2), "x + y = 5", pos="left", size="footnotesize")
    c.label((-2.5, -1.2), "xy = 3", pos="above left", size="footnotesize", color="accent")
    c.label((5.8, 5.8), "y = x", pos="below right", size="footnotesize", color="muted")
