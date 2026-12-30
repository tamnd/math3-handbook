"""A14, Chapter 6, fig:alc-factor. The product 2 x 3 as a grid. The classes of theta are the rows and the classes of
phi are the columns. Checked: theta and phi are the kernels of the two projections, both respect the coordinatewise
join and meet, theta meets phi in the diagonal, and theta followed by phi relates each two points."""

from itertools import product

from mhb.figlib import figure

P = list(product(range(3), range(2)))       # (column, row): the first coordinate in 3, the second in 2


def jn(u, v):
    return (max(u[0], v[0]), max(u[1], v[1]))


def mt(u, v):
    return (min(u[0], v[0]), min(u[1], v[1]))


THETA = {(u, v) for u in P for v in P if u[1] == v[1]}    # the rows
PHI = {(u, v) for u in P for v in P if u[0] == v[0]}      # the columns
for r in (THETA, PHI):
    assert all((jn(u, w), jn(v, w)) in r and (mt(u, w), mt(v, w)) in r for (u, v) in r for w in P)
assert THETA & PHI == {(u, u) for u in P}
assert all(any((u, w) in THETA and (w, v) in PHI for w in P) for u in P for v in P)

ALT = ("A grid of six points in two rows of three. Each row lies in a colored band, the classes of theta. Each "
       "column lies in a band of a second color, the classes of phi. Lines join neighbors in the grid.")

DX, DY = 1.0, 1.0


@figure("a14-alc-factor", size=(2.6, 1.6), alt=ALT)
def factor(c):
    for y in range(2):
        c.region([(-0.25, y * DY - 0.17), (2 * DX + 0.25, y * DY - 0.17), (2 * DX + 0.25, y * DY + 0.17),
                  (-0.25, y * DY + 0.17)], color="series1")
    for x in range(3):
        c.region([(x * DX - 0.12, -0.3), (x * DX + 0.12, -0.3), (x * DX + 0.12, DY + 0.3), (x * DX - 0.12, DY + 0.3)],
                 color="series2")
    for (x, y) in P:
        if x < 2:
            c.segment((x * DX, y * DY), ((x + 1) * DX, y * DY), color="ink", width=0.5)
        if y < 1:
            c.segment((x * DX, y * DY), (x * DX, (y + 1) * DY), color="ink", width=0.5)
    for (x, y) in P:
        c.point((x * DX, y * DY), r=1.9)
    c.label((2 * DX + 0.3, 0), r"\theta", pos="right", color="series1")
    c.label((2 * DX + 0.3, DY), r"\theta", pos="right", color="series1")
    c.label((0, DY + 0.35), r"\varphi", pos="above", color="series2")
