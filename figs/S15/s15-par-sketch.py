"""S15, Chapter 9, fig:par-sketch (04-par-sketching.md).

The sketch of y = x^2 - 2x - 3 from five points: the vertex (1, -4), the x-intercepts (-1, 0) and (3, 0), the
y-intercept (0, -3) and its mirror point (2, -3). The axis x = 1 is dashed.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x: x * x - 2 * x - 3
assert f(1) == -4 and f(-1) == f(3) == 0 and f(0) == f(2) == -3


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-sketch", size=(WIDE, 2.8), aspect="auto", alt="An upward parabola with its lowest point at (1, -4) on a dashed vertical axis. It crosses the x-axis at -1 and 3 and the y-axis at -3. A dotted horizontal segment joins (0, -3) with its mirror point (2, -3).")
def sketch(c):
    halo_axes(c, -2.6, 4.6, -4.9, 5.4, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-4, 2, 4], grid=True)
    m = sqrt(9)
    c.segment((1, -4.7), (1, 5.2), color="muted", dash="dashed")
    c.segment((0, -3), (2, -3), color="muted", dash="dotted")
    c.function(f, 1 - m, 1 + m, color="ink")
    c.point((1, -4), "(1, -4)", pos="below right", color="accent")
    # The steep branches pass close to the labels of the zeros, so these labels get a halo.
    for p, pos in (((-1, 0), "above left"), ((3, 0), "above right")):
        c.point(p, color="accent")
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, color="accent", halo=True)
    c.point((0, -3), "(0, -3)", pos="left", color="accent")
    c.point((2, -3), "(2, -3)", pos="right", color="accent")
    c.label((1, 4.8), "x = 1", pos="right", size="footnotesize", color="muted")
