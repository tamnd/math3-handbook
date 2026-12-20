"""S10, Chapter 11, fig:quad-plot. Plotting a point: A(-2, 3) is 2 units to the left of the origin and 3 units up;
B(3, -1) is 3 units to the right and 1 unit down. The moves are drawn as arrows, across first, then up or down."""

from mhb.figlib import FULL, figure
from _s10 import plane

POINTS = [((-2, 3), "A", "above left"), ((3, -1), "B", "below right")]


def halo_labels(c, n0):
    """Give a halo to the labels drawn since item n0 (the numbers of the plane), so that the lines of the
    figure that cross them stop short of the text."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s10-quad-plot", size=(FULL * 0.62, 3.3), alt="A coordinate plane from -4 to 4 across and -3 to 4 up. From the origin an arrow goes 2 units left along the x-axis, then 3 units up, to the point A at (-2, 3). Another path goes 3 units right, then 1 unit down, to the point B at (3, -1).")
def plot(c):
    n0 = len(c.items)
    P = plane(c, -4, 4, -3, 4, unit=0.5)
    halo_labels(c, n0)
    for (a, b), name, pos in POINTS:
        c.path([P((0, 0)), P((a, 0))], color="accent", width=1.0, arrow="->", dash="dashed" if a < 0 else "solid")
        c.path([P((a, 0)), P((a, b))], color="accent", width=1.0, arrow="->", dash="dashed" if b < 0 else "solid")
        c.point(P((a, b)), color="accent", r=2.6)
        c.label(P((a, b)), f"{name}({a}, {b})", pos=pos, size="small", gap=3)
