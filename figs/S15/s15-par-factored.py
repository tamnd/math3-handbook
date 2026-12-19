"""S15, Chapter 9, fig:par-factored (04-par-sketching.md).

The parabola y = 2(x + 1)(x - 3) with the roots -1 and 3, the axis x = 1 halfway between them (a brace on each half),
the vertex (1, -8), the y-intercept (0, -6) and its mirror point (2, -6).
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x: 2 * (x + 1) * (x - 3)
assert f(1) == -8 and f(0) == f(2) == -6


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-factored", size=(WIDE, 2.8), aspect="auto", alt="An upward parabola that crosses the x-axis at -1 and 3. A dashed vertical axis at x = 1 lies halfway between the two crossings; two equal braces of length 2 mark the halves. The lowest point is (1, -8).")
def factored(c):
    # The parabola runs through the ticks at -1 and 3, so their labels sit beside the ticks, off the curve.
    halo_axes(c, -2.2, 4.2, -9.2, 6.4, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-8, -4, 4], grid=True,
              xticklabels=["-2", "", "1", "2", "", "4"])
    c.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    c.label((3, 0), "3", pos="below right", size="footnotesize", gap=2.6)
    m = sqrt(7)
    c.segment((1, -9), (1, 6.2), color="muted", dash="dashed")
    c.function(f, 1 - m, 1 + m, color="ink")
    # The tip of the left brace is on the y-axis, so the labels of the braces are separate labels with a halo.
    for x0 in (-1, 1):
        c.brace((x0, 1.0), (x0 + 2, 1.0))
        c.label((x0 + 1, 1.0), "2", pos="above", size="footnotesize", gap=7, halo=True)
    c.point((-1, 0), color="accent")
    c.point((3, 0), color="accent")
    c.point((1, -8), "(1, -8)", pos="below right", color="accent")
    c.point((0, -6), "(0, -6)", pos="left", color="ink")
    c.point((2, -6), "(2, -6)", pos="right", color="ink")
    c.label((1, 5.6), "x = 1", pos="right", size="footnotesize", color="muted")
