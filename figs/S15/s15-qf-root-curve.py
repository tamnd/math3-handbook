"""S15, Chapter 8, fig:qf-root-curve (05-qf-reducible.md).

The line y = x, the upper curve y = sqrt(x + 6) (ink) and the lower curve y = -sqrt(x + 6) (dashed, muted). The
line meets the upper curve at (3, 3) and the lower curve at (-2, -2).
"""
from math import sqrt

from mhb.figlib import WIDE, figure

assert sqrt(3 + 6) == 3 and -sqrt(-2 + 6) == -2


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-qf-root-curve", size=(WIDE, 2.6), aspect="auto", alt="A sideways parabola opening to the right from the point (-6, 0). Its upper half is solid and its lower half is dashed. A straight line through the origin at 45 degrees meets the upper half at (3, 3) and the lower half at (-2, -2).")
def rootcurve(c):
    # The line y = x runs through the corner below left of the origin, so there is no "0" label there.
    halo_axes(c, -6.5, 5, -4, 4, xticks=[-6, -4, -2, 2, 4], yticks=[-3, -2, 2, 3], grid=True, zero="")
    xs = [-6 + 10.8 * (k / 200) ** 2 for k in range(201)]
    c.curve([(x, sqrt(x + 6)) for x in xs], color="ink")
    c.curve([(x, -sqrt(x + 6)) for x in xs], color="muted", dash="dashed")
    c.segment((-3.6, -3.6), (3.8, 3.8), color="accent")
    c.point((3, 3), "(3, 3)", pos="above left", color="accent")
    c.point((-2, -2), color="accent")
    c.label((-3.8, -2.6), "(-2, -2)", pos="center", size="footnotesize", color="accent")
    c.label((-4.5, sqrt(1.5)), r"y = \sqrt{x + 6}", pos="above left", size="footnotesize")
    c.label((-5.0, -1.0), r"y = -\sqrt{x + 6}", pos="below left", size="footnotesize", color="muted")
    c.label((3.8, 3.8), "y = x", pos="right", size="footnotesize", color="accent")
