"""S15, Chapter 12, fig:sys-two-parabolas (05-sys-two-parabolas.md).

(a) y = x^2 - 2x and y = -x^2 + 4x - 4 meet at (1, -1) and (2, 0). (b) y = x^2 + 2x and y = x^2 - 4x + 6 meet once,
at (1, 3). The first parabola of each panel is series1, the second series2.
"""
from mhb.figlib import FULL, figure

f1, g1 = (lambda x: x * x - 2 * x), (lambda x: -x * x + 4 * x - 4)
f2, g2 = (lambda x: x * x + 2 * x), (lambda x: x * x - 4 * x + 6)
assert f1(1) == g1(1) == -1 and f1(2) == g1(2) == 0 and f2(1) == g2(1) == 3


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-sys-two-parabolas", size=(FULL, 2.3), panels=2, aspect="auto", alt="Two panels. In the first, an upward parabola and a downward parabola cross at (1, -1) and (2, 0). In the second, two upward parabolas of the same shape, one with its vertex to the left and one to the right, cross once at (1, 3).")
def two(a, b):
    halo_axes(a, -1.5, 4.5, -5, 4, xticks=[-1, 1, 2, 3, 4], yticks=[-4, -2, 2], grid=True)
    a.function(f1, -1.2, 3.4, color="series1", ymax=4)
    a.function(g1, -0.1, 4.1, color="series2")
    a.point((1, -1), "(1, -1)", pos="below right", color="ink")
    a.point((2, 0), "(2, 0)", pos="above left", color="ink")
    a.label((3.2, f1(3.2)), "y = x^2 - 2x", pos="right", size="footnotesize", color="series1")
    a.label((0.1, g1(0.1)), "y = -x^2 + 4x - 4", pos="left", size="footnotesize", color="series2")
    a.caption = "two common points"
    # y = x^2 + 2x runs through the corner below left of the origin, so this panel has no "0" there.
    halo_axes(b, -3.5, 5.5, -2, 9, xticks=[-2, 1, 2, 4], yticks=[3, 6], grid=True, zero="")
    b.function(f2, -3.4, 1.8, color="series1", ymax=9)
    b.function(g2, -0.4, 5.4, color="series2", ymax=9)
    b.point((1, 3), "(1, 3)", pos="right", color="ink")
    b.label((-3.2, f2(-3.2)), "y = x^2 + 2x", pos="above right", size="footnotesize", color="series1")
    b.label((2, 2), "y = x^2 - 4x + 6", pos="below right", size="footnotesize", color="series2")
    b.caption = "one common point"
