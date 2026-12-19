"""S17, Chapter 1, fig:dom-vlt (03-dom-graph.md).

The vertical line test. (a) y = x^2 - 2 and the line x = 1.5, one common point. (b) The circle x^2 + y^2 = 25 and the
line x = 3, common points (3, 4) and (3, -4). (c) The curve x = y^2 and the line x = 4, common points (4, 2), (4, -2).
"""
import math

from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

assert 3 ** 2 + 4 ** 2 == 25 and 2 ** 2 == 4


@figure("s17-dom-vlt", size=(FULL, 2.0), panels=3, share=False, aspect="equal", alt="Three panels with a dashed vertical line each. In the first, the line crosses an upward parabola once. In the second, the line crosses a circle of radius 5 at two points. In the third, the line crosses a parabola that opens to the right at two points.")
def vlt(a, b, c):
    _n = len(a.items)
    a.axes(-3, 3, -2.5, 5, xticks=[-2, 2], yticks=[2, 4])
    halo_ticks(a, _n)
    a.function(lambda x: x * x - 2, -2.6, 2.6, color="ink", ymax=5)
    a.segment((1.5, -2.5), (1.5, 5), color="muted", dash="dashed")
    a.point((1.5, 0.25), color="accent")
    a.caption = "one point: a graph"
    # the circle passes through the four ticks: their labels go outside it
    b.axes(-6, 7, -6, 7, xticks=[-5, 5], yticks=[-5, 5], xticklabels=["", ""], yticklabels=["", ""])
    for t, px, py in ((-5, "below left", "below left"), (5, "below right", "above left")):
        b.label((t, 0), f"{t}", pos=px, size="footnotesize", gap=2.6)
        b.label((0, t), f"{t}", pos=py, size="footnotesize", gap=2.6)
    b.circle((0, 0), 5, color="ink")
    b.segment((3, -6), (3, 6), color="muted", dash="dashed")
    b.point((3, 4), "(3, 4)", pos="right", color="accent", size="footnotesize")
    b.point((3, -4), "(3, -4)", pos="right", color="accent", size="footnotesize")
    b.caption = "two points: not a graph"
    _n = len(c.items)
    c.axes(-1, 6, -3, 3, xticks=[2, 4], yticks=[-2, 2])
    halo_ticks(c, _n)
    c.curve([(y * y, y) for y in [k / 20 - 2.4 for k in range(97)]], color="ink")
    c.segment((4, -3), (4, 3), color="muted", dash="dashed")
    c.point((4, 2), color="accent")
    c.point((4, -2), color="accent")
    c.caption = "two points: not a graph"
    assert math.isclose(1.5 ** 2 - 2, 0.25)
