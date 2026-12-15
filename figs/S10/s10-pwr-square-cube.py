"""S10, Chapter 10, fig:pwr-square-cube. Left: a square of 4 by 4 unit squares, so 4^2 = 16. Right: a cube of
2 by 2 by 2 unit cubes, so 2^3 = 8, drawn in oblique view with its front, top and right faces cut into units."""

from mhb.figlib import HALF, figure, tint

U = 0.42            # the side of a unit square
C = 0.55            # the edge of a unit cube
DEP = (0.3, 0.24)   # the oblique step for one unit of depth


def quad(c, p, a, b, n, fill):
    """The face p + s*a + t*b for 0 <= s, t <= n, filled, with the unit lines."""
    pt = lambda s, t: (p[0] + s * a[0] + t * b[0], p[1] + s * a[1] + t * b[1])
    c.polygon([pt(0, 0), pt(n, 0), pt(n, n), pt(0, n)], fill=fill, color="accent", width=0.9)
    for k in range(1, n):
        c.path([pt(k, 0), pt(k, n)], color="accent", width=0.4)
        c.path([pt(0, k), pt(n, k)], color="accent", width=0.4)


@figure("s10-pwr-square-cube", size=(HALF * 1.6, 1.9), alt="Left: a square cut into 4 rows of 4 unit squares, labelled 4 squared equals 16. Right: a cube built from 2 layers of 2 by 2 unit cubes, labelled 2 cubed equals 8.")
def square_cube(c):
    n = 4
    quad(c, (0, 0), (U, 0), (0, U), n, tint("accent", 0.85))
    c.label((n * U / 2, 0), f"{n}^{{2}} = {n ** 2}", pos="below", size="small")
    m = 2
    x0 = n * U + 0.9
    quad(c, (x0, 0), (C, 0), (0, C), m, tint("accent", 0.8))
    quad(c, (x0, m * C), (C, 0), DEP, m, tint("accent", 0.9))
    quad(c, (x0 + m * C, 0), DEP, (0, C), m, tint("accent", 0.7))
    assert m ** 3 == 8
    c.label((x0 + m * C / 2, 0), f"{m}^{{3}} = {m ** 3}", pos="below", size="small")
