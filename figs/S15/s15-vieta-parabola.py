"""S15, Chapter 11, fig:vieta-parabola (01-vieta-formulas.md).

The parabola y = x^2 - 10x + 21 = (x - 3)(x - 7) with the roots 3 and 7, the axis x = 5 (half the sum 10) and the
vertex (5, -4); braces show that each root is 2 from the axis.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x * x - 10 * x + 21
assert f(3) == f(7) == 0 and f(5) == -4


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-vieta-parabola", size=(WIDE, 2.4), aspect="auto", alt="An upward parabola that crosses the x-axis at 3 and 7, with its lowest point at (5, -4). A dashed vertical line at x = 5. Two braces above the x-axis show the distances 2 from 3 to 5 and from 5 to 7.")
def parabola(c):
    # The curve runs through the ticks at 3 and 7 and the dashed line through the tick at 5, so these labels sit
    # beside their ticks.
    halo_axes(c, -0.5, 9.5, -5, 9, xticks=[1, 3, 5, 7, 9], yticks=[-4, 4, 8], grid=True,
              xticklabels=["1", "", "", "", "9"])
    for x, pos in ((3, "below left"), (5, "below right"), (7, "below right")):
        c.label((x, 0), str(x), pos=pos, size="footnotesize", gap=2.6)
    c.segment((5, -4.8), (5, 8.5), color="muted", dash="dashed")
    c.function(f, 1.2, 8.8, color="ink")
    c.point((3, 0), color="accent")
    c.point((7, 0), color="accent")
    c.point((5, -4), "(5, -4)", pos="below right", color="ink")
    c.brace((3, 0.3), (5, 0.3), "2", size="footnotesize")
    c.brace((5, 0.3), (7, 0.3), "2", size="footnotesize")
    c.label((5, 8.5), "x = 5", pos="right", size="footnotesize", color="muted")
    c.label((8.6, f(8.6)), "y = x^2 - 10x + 21", pos="left", size="footnotesize")
