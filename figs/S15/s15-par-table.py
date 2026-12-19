"""S15, Chapter 9, fig:par-table (01-par-basic.md).

The points of the table of y = x^2 for x = -3, -2, -1, -1/2, 0, 1/2, 1, 2, 3, and the graph through them. Dashed
segments join (-2, 4) with (2, 4) and (-1, 1) with (1, 1) to show the symmetry about the y-axis.
"""
from mhb.figlib import WIDE, figure

XS = [-3, -2, -1, -0.5, 0, 0.5, 1, 2, 3]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-table", size=(WIDE, 2.8), aspect="auto", alt="A U-shaped curve with its lowest point at the origin, through nine marked dots from (-3, 9) to (3, 9). Two horizontal dashed segments join the mirror points at heights 1 and 4.")
def table(c):
    halo_axes(c, -3.6, 3.6, -0.6, 9.8, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 4, 9], grid=True)
    c.function(lambda x: x * x, -3.1, 3.1, color="ink")
    c.segment((-2, 4), (2, 4), color="muted", dash="dashed")
    c.segment((-1, 1), (1, 1), color="muted", dash="dashed")
    for x in XS:
        c.point((x, x * x), color="accent")
    c.label((2, 4), "(2, 4)", pos="right", size="footnotesize")
    c.label((-2, 4), "(-2, 4)", pos="left", size="footnotesize")
    c.label((2.3, 7.5), "y = x^2", pos="left", size="footnotesize")
