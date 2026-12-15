"""S9, Chapter 10, fig:scl-factor. An L shape 2 by 3 on a grid, its enlargement with the scale factor 2 (4 by 6)
and its reduction with the scale factor 1/2 (1 by 1.5)."""

from mhb.figlib import FULL, figure, tint

L = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 3), (0, 3)]


def shape(c, x0, k, fill, w, h):
    pts = [(x0 + k * x, k * y) for x, y in L]
    c.polygon(pts, fill=fill, color="ink", width=0.9)
    c.label((x0 + k * 1, 0), w, pos="below", size="small", gap=3)
    c.label((x0, k * 1.5), h, pos="left", size="small", gap=3)


@figure("s9-scl-factor", size=(FULL, 2.6), alt="A grid with three L shapes. Middle: the shape, 2 wide and 3 tall. Left: the enlargement with the scale factor 2, 4 wide and 6 tall. Right: the reduction with the scale factor one half, 1 wide and 1.5 tall.")
def factor(c):
    for i in range(0, 15):
        c.path([(i, 0), (i, 6.5)], color="light", width=0.4, layer=0)
    for j in range(0, 7):
        c.path([(0, j), (14, j)], color="light", width=0.4, layer=0)
    shape(c, 0.0, 2, tint("accent", 0.55), "4", "6")
    shape(c, 6.0, 1, tint("accent", 0.8), "2", "3")
    shape(c, 10.0, 0.5, tint("accent", 0.55), "1", "1.5")
    c.text((2, -0.9), "enlargement, $\\times 2$", pos="center", size="small")
    c.text((7, -0.9), "the shape", pos="center", size="small")
    c.text((11, -0.9), "reduction, $\\times \\tfrac{1}{2}$", pos="center", size="small")
