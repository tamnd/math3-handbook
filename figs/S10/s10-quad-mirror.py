"""S10, Chapter 11, fig:quad-mirror. The point A(3, 2) and its three mirror images: (3, -2) in the x-axis, (-3, 2)
in the y-axis and (-3, -2) in the origin. Each image changes the sign of one coordinate, or of both."""

from mhb.figlib import FULL, figure
from _s10 import plane

A = (3, 2)
IMAGES = [((A[0], -A[1]), "below right"), ((-A[0], A[1]), "above left"), ((-A[0], -A[1]), "below left")]


def halo_labels(c, n0):
    """Give a halo to the labels drawn since item n0 (the numbers of the plane), so that the lines of the
    figure that cross them stop short of the text."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s10-quad-mirror", size=(FULL * 0.62, 3.0), alt="A coordinate plane from -4 to 4 across and -3 to 3 up. The point A at (3, 2) and its images (3, -2), (-3, 2) and (-3, -2). Dashed lines join A to (3, -2) across the x-axis, A to (-3, 2) across the y-axis, and A to (-3, -2) through the origin. The four points are the corners of a rectangle with its centre at the origin.")
def mirror(c):
    n0 = len(c.items)
    P = plane(c, -4, 4, -3, 3, unit=0.5)
    halo_labels(c, n0)
    for (a, b), _ in IMAGES:
        c.path([P(A), P((a, b))], color="muted", width=0.6, dash="dashed")
    c.point(P(A), color="accent", r=2.8)
    c.label(P(A), "A(3, 2)", pos="above right", size="footnotesize", gap=3)
    for (a, b), pos in IMAGES:
        c.point(P((a, b)), color="accent", r=2.6, hollow=True)
        c.label(P((a, b)), f"({a}, {b})", pos=pos, size="footnotesize", gap=3)
