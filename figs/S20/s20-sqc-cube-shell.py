"""S20, Chapter 9, fig:sqc-cube-shell (03-sqc-telescoping.md).

The pieces of a cube of side k + 1 = 4, in a row: the cube of side k = 3, three slabs 3 x 3 x 1, three rods
3 x 1 x 1 and one unit cube. Slabs and rods are stacked with a gap of 1. Drawn in an oblique view: the point (x, y, z)
goes to (x + 0.45 y, z + 0.3 y), y points back. Each box shows its front, top and right faces as unit squares, and
lower boxes are drawn first. Below each group is its volume; the volumes add up to 4^3 = 64.
"""
from mhb.figlib import FULL, figure

k = 3
boxes = [(0, k, 0, k, 0, k, 0.85)]                                       # (x0, x1, y0, y1, z0, z1, shade)
boxes += [(5.6, 5.6 + k, 0, k, 2 * m, 2 * m + 1, 0.6) for m in range(3)]   # slabs
boxes += [(11.2, 11.2 + k, 0, 1, 1.6 * m, 1.6 * m + 1, 0.4) for m in range(3)]  # rods
boxes += [(15.9, 16.9, 0, 1, 0, 1, 0.2)]                                   # unit cube
vol = [round((b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]), 9) for b in boxes]
assert vol[0] == k ** 3 and vol[1:4] == [k * k] * 3 and vol[4:7] == [k] * 3 and vol[7] == 1
assert sum(vol) == (k + 1) ** 3 == k ** 3 + 3 * k * k + 3 * k + 1 == 64
GROUPS = [(0, k + 0.45 * k, "27 = 3^3"), (5.6, 5.6 + k + 0.45 * k, "27 = 3 \\cdot 3^2"),
          (11.2, 11.2 + k + 0.45, "9 = 3 \\cdot 3"), (15.9, 16.9 + 0.45, "1")]


def P(x, y, z):
    return (x + 0.45 * y, z + 0.3 * y)


def box(c, x0, x1, y0, y1, z0, z1, s):
    """The front, top and right faces, each as unit squares with an edge, so that later boxes cover earlier ones."""
    nx, ny, nz = round(x1 - x0), round(y1 - y0), round(z1 - z0)
    for i in range(nx):
        for m in range(nz):
            q = [(x0 + i, y0, z0 + m), (x0 + i + 1, y0, z0 + m), (x0 + i + 1, y0, z0 + m + 1), (x0 + i, y0, z0 + m + 1)]
            c.region([P(*p) for p in q], color="accent", k=s, edge="ink", width=0.4)
        for m in range(ny):
            q = [(x0 + i, y0 + m, z1), (x0 + i + 1, y0 + m, z1), (x0 + i + 1, y0 + m + 1, z1), (x0 + i, y0 + m + 1, z1)]
            c.region([P(*p) for p in q], color="accent", k=s + (1 - s) * 0.45, edge="ink", width=0.4)
    for m in range(ny):
        for t in range(nz):
            q = [(x1, y0 + m, z0 + t), (x1, y0 + m + 1, z0 + t), (x1, y0 + m + 1, z0 + t + 1), (x1, y0 + m, z0 + t + 1)]
            c.region([P(*p) for p in q], color="accent", k=s * 0.75, edge="ink", width=0.4)


@figure("s20-sqc-cube-shell", size=(FULL * 0.9, 1.8), alt="The pieces of a cube of side 4, in a row. First a cube of 3 by 3 by 3 small cubes, 27 in all. Then three flat slabs of 3 by 3 by 1, 27 small cubes in all. Then three rods of 3 by 1 by 1, 9 small cubes in all. Last one small cube. Plus signs stand between the groups.")
def cube_shell(c):
    for b in sorted(boxes, key=lambda b: (b[0], b[4])):
        box(c, *b)
    for x0, x1, text in GROUPS:
        c.label(((x0 + x1) / 2, -0.2), text, pos="below", size="footnotesize")
    for x in (4.9, 10.5, 15.2):
        c.label((x, 1.5), "+", pos="center")
