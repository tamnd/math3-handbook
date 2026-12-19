"""S15, Chapter 9, fig:par-family (01-par-basic.md).

The graphs of y = x^2/2, y = x^2, y = 2x^2 and y = -x^2 in one window. All have the vertex at the origin. The larger a
is, the narrower the graph; y = -x^2 is the mirror image of y = x^2 in the x-axis.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

TOP = 4.5
SPOTS = [(2.6, 3.0, "below right"), (2.12, 4.5, "right"), (-1.5, 4.5, "above"), (2.15, -4.5, "right")]
CURVES = [(0.5, "ink", r"y = \tfrac{1}{2}x^2", "dashed"), (1, "ink", "y = x^2", "solid"), (2, "accent", "y = 2x^2", "solid"), (-1, "muted", "y = -x^2", "solid")]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-family", size=(WIDE, 2.9), aspect="auto", alt="Four curves through the origin. Three open upward: a wide one, a middle one and a narrow one. The fourth opens downward and is the mirror image of the middle one.")
def family(c):
    halo_axes(c, -3.4, 3.4, -4.8, 4.8, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-4, -2, 2, 4], grid=True)
    for a, col, name, dash in CURVES:
        m = sqrt(TOP / abs(a))
        c.function(lambda x, a=a: a * x * x, -m, m, color=col, dash=dash)
    for (x, y, pos), (a, col, name, dash) in zip(SPOTS, CURVES):
        c.label((x, y), name, pos=pos, size="footnotesize", color=col)
