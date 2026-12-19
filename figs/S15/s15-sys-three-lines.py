"""S15, Chapter 12, fig:sys-three-lines (02-sys-how-many.md).

The parabola y = x^2 - 4x + 5 and the parallel lines y = 2x - 3 (two points (2, 1), (4, 5)), y = 2x - 4 (one point
(3, 2)) and y = 2x - 5 (no point), in the three series colours.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x * x - 4 * x + 5
assert f(2) == 1 and f(4) == 5 and f(3) == 2


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-sys-three-lines", size=(WIDE, 2.6), aspect="auto", alt="An upward parabola with its vertex at (2, 1) and three parallel rising lines. The highest line cuts the parabola at (2, 1) and (4, 5). The middle line touches it at (3, 2). The lowest line passes below the parabola.")
def three(c):
    halo_axes(c, -0.5, 6, -3, 8, xticks=[1, 2, 3, 4, 5], yticks=[2, 4, 6], grid=True)
    c.function(f, -0.2, 5.4, color="ink", ymax=8)
    for n, col in ((-3, "series1"), (-4, "series2"), (-5, "series3")):
        c.function(lambda x, n=n: 2 * x + n, 0.5, 5.6, color=col)
        c.label((5.6, 2 * 5.6 + n), f"y = 2x - {-n}", pos="right", size="footnotesize", color=col)
    # The lines pass close to every point label, so the labels get a halo.
    for p, col, pos in (((2, 1), "series1", "left"), ((4, 5), "series1", "left"), ((3, 2), "series2", "below right")):
        c.point(p, color=col)
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, color=col, halo=True)
