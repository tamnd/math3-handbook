"""S15, Chapter 2, fig:surd-parabola.

The graph of y = x^2 with the level lines y = 5 (two meeting points at x = -sqrt(5) and sqrt(5)), y = 0 (one point,
the origin) and y = -2 (no point).
"""
import math

from mhb.figlib import WIDE, figure, style

r = math.sqrt(5)
assert math.isclose(r * r, 5) and math.isclose((-r) ** 2, 5)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-surd-parabola", size=(WIDE, 2.5), aspect="auto", alt="A U-shaped parabola y = x squared. A horizontal line at height 5 cuts it at two points, at minus root 5 and root 5. The x-axis touches it at the origin. A dashed horizontal line at height -2 lies below it and misses it.")
def parabola(c):
    # The line y = 5 runs through the tick label 5, so that label sits above left of its tick.
    halo_axes(c, -3.4, 3.4, -2.8, 8.6, xticks=[-3, -2, -1, 1, 2, 3], yticks=[5], yticklabels=[""])
    c.label((0, 5), "5", pos="above left", size="footnotesize", gap=2.6)
    c.function(lambda x: x * x, -2.9, 2.9, color="accent")
    c.segment((-3.2, 5), (3.2, 5), color="ink", width=style.VECTOR)
    c.segment((-3.2, -2), (3.2, -2), color="muted", width=style.VECTOR, dash="dashed")
    for s in (-1, 1):
        c.segment((s * r, 0), (s * r, 5), color="muted", width=style.CONSTR, dash="dotted")
        c.point((s * r, 5), color="accent", r=2.2)
    c.label((-r, 0), r"-\sqrt{5}", pos="below left", size="scriptsize", color="accent")
    c.label((r, 0), r"\sqrt{5}", pos="below right", size="scriptsize", color="accent")
    c.point((0, 0), color="accent", r=2.2)
    c.label((3.2, 5), "y = 5", pos="right", size="footnotesize")
    c.label((3.2, -2), "y = -2", pos="right", size="footnotesize", color="muted")
    c.label((2.6, 7.2), "y = x^2", pos="left", size="footnotesize", color="accent")
