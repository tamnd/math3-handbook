"""S10, Chapter 11, fig:quad-rectangle. The rectangle with the corners (-3, -2), (4, -2), (4, 1) and (-3, 1). The
bottom side has the length |-3 - 4| = 7 and the right side |-2 - 1| = 3, so the area is 21."""

from mhb.figlib import FULL, figure, tint
from _s10 import plane

CORNERS = [((-3, -2), "below left"), ((4, -2), "below right"), ((4, 1), "above right"), ((-3, 1), "above left")]


def halo_labels(c, n0):
    """Give a halo to the labels drawn since item n0 (the numbers of the plane), so that the lines of the
    figure that cross them stop short of the text."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s10-quad-rectangle", size=(FULL * 0.7, 3.0), alt="A coordinate plane from -4 to 6 across and -4 to 3 up, with a shaded rectangle whose corners are (-3, -2), (4, -2), (4, 1) and (-3, 1). A brace under the bottom side is labelled 7, and a brace on the right of the right side is labelled 3.")
def rectangle(c):
    U = 0.45
    pts = [(a * U, b * U) for (a, b), _ in CORNERS]
    c.polygon(pts, fill=tint("accent", 0.85), color=None)
    n0 = len(c.items)
    P = plane(c, -4, 6, -4, 3, unit=U)
    halo_labels(c, n0)
    c.polygon([P(p) for p, _ in CORNERS], color="accent", width=1.1)
    (x0, y0), (x1, _), (_, y1), _ = [p for p, _ in CORNERS]
    assert abs(x0 - x1) == 7 and abs(y0 - y1) == 3 and abs(x0 - x1) * abs(y0 - y1) == 21
    for (a, b), pos in CORNERS:
        c.point(P((a, b)), color="accent", r=2.4)
        c.label(P((a, b)), f"({a}, {b})", pos=pos, size="footnotesize", gap=3)
    c.brace(P((x1, y0 - 0.6)), P((x0, y0 - 0.6)), "7", size="small")
    c.brace(P((x1 + 0.3, y1)), P((x1 + 0.3, y0)), "3", size="small")
