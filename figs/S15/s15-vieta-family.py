"""S15, Chapter 11, fig:vieta-family (05-vieta-parameter.md).

The parabolas y = x^2 - 2(m + 1)x + m^2 + 3 for m = 0, 1, 2, 3, with the vertices (m + 1, 2 - 2m). For m = 0 no
roots, for m = 1 the double root 2, for m = 2 the roots 3 +- sqrt 2, for m = 3 the roots 2 and 6.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x, m: x * x - 2 * (m + 1) * x + m * m + 3
assert f(2, 1) == 0 and abs(f(3 + sqrt(2), 2)) < 1e-12 and f(2, 3) == f(6, 3) == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under the axis names, because a curve crosses the name y. The tick labels get
    no halo, because the curves pass through the roots 2 and 6, and a halo there would cut them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label" and it["text"] in ("$x$", "$y$"):
            it["halo"] = True


@figure("s15-vieta-family", size=(WIDE, 2.6), aspect="auto", alt="Four upward parabolas of the same shape, each lower and further right than the one before. The first stays above the x-axis, the second touches it at 2, and the third and fourth cross it twice.")
def family(c):
    halo_axes(c, -0.5, 7.5, -5, 8, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[-4, -2, 2, 4, 6], grid=True)
    for m in range(4):
        col = f"series{m + 1}"
        c.function(lambda x, m=m: f(x, m), -0.5, 7.5, color=col, ymax=8.2)
        c.label((0.2, -1.4 - 0.95 * m), f"m = {m}", pos="right", size="footnotesize", color=col)
    c.point((2, 0), color="series2")
    for x in (3 - sqrt(2), 3 + sqrt(2)):
        c.point((x, 0), color="series3")
    for x in (2, 6):
        c.point((x, 0), color="series4")
