"""S24, Chapter 5, fig:fdx-fold (02-fdx-reflection.md).

Folding paper: fold the point D of the line y = -1 onto F = (0, 1). The crease is the perpendicular bisector of FD.
For D = (d, -1) it passes through (d/2, 0) with the slope d/2, and it touches the parabola x^2 = 4y at (d, d^2/4).
Seventeen creases, for d = -4, -3.5, ..., 4, outline the parabola.
"""
from mhb.figlib import WIDE, figure

DS = [-4 + 0.5 * i for i in range(17)]
for d in DS:
    # the crease y = (d/2)(x - d/2) passes through the point of contact (d, d^2/4)
    assert abs((d / 2) * (d - d / 2) - d * d / 4) < 1e-12

ALT = ("A horizontal line y = -1 and the point F at (0, 1) above it. Seventeen thin straight creases, each the "
       "perpendicular bisector of F and a point of the line, cross one another. Together they outline a parabola "
       "that opens upward with its vertex at the origin, drawn thick.")


@figure("s24-fdx-fold", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def fold(c):
    X0, X1, Y0, Y1 = -4.5, 4.5, -1.4, 3.6
    for d in DS:
        m = d / 2
        pts = []
        for x in (X0, X1):
            y = m * (x - d / 2)
            pts.append((x, y))
        # clip to the box in y
        (xa, ya), (xb, yb) = pts
        def clip(x, y, xo, yo):
            if y > Y1:
                return (xo + (Y1 - yo) / m, Y1)
            if y < Y0:
                return (xo + (Y0 - yo) / m, Y0)
            return (x, y)
        p = clip(xa, ya, d / 2, 0.0)
        q = clip(xb, yb, d / 2, 0.0)
        c.segment(p, q, color="muted", width=0.5)
        c.point((d, -1), color="muted", r=1.0)
    c.segment((X0, -1), (X1, -1), color="ink", width=1.2)
    c.function(lambda x: x * x / 4, -3.8, 3.8, width=1.8)
    c.point((0, 1), "F", pos="above", color="accent")
