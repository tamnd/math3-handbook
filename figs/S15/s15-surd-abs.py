"""S15, Chapter 2, fig:surd-abs.

The graph of y = sqrt(x^2), which is the graph of y = |x|, and the dashed line y = x, which agrees with it only for
x >= 0.
"""
import math

from mhb.figlib import figure, style

for x in (-3, -1.5, 0, 2):
    assert math.sqrt(x * x) == abs(x)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-surd-abs", size=(3.1, 2.4), alt="A V-shaped graph with its corner at the origin, the graph of y equals root of x squared. A dashed line y = x goes through the origin and lies on the right arm of the V, but goes below the axis on the left.")
def absgraph(c):
    # The line y = x runs below left of the origin, so the label 0 sits below right of it.
    halo_axes(c, -3.6, 3.6, -2.3, 3.6, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-2, -1, 1, 2, 3], zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    c.segment((-2.3, -2.3), (0, 0), color="muted", width=style.VECTOR, dash="dashed")
    c.function(lambda x: math.sqrt(x * x), -3.3, 3.3, n=200, color="accent")
    c.label((-2.9, 2.9), r"y = \sqrt{x^2}", pos="left", color="accent", size="footnotesize")
    c.label((-2.0, -2.0), "y = x", pos="right", color="muted", size="footnotesize")
