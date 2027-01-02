"""C21, Chapter 3, fig:nfix-kuhn-cells. The 36 Kuhn cells of V_6 for n = 2.

A Kuhn cell is a pair (z, pi) of a point z of Z^2 and an order pi of {1, 2}; its chain is z, z + e_pi(1),
z + e_pi(1) + e_pi(2) in the coordinates y = (y_1, y_2), and the cell belongs to the grid when the whole chain lies
in Y_6 = {0 <= y_1 <= y_2 <= 6}. The program lists these cells, checks that there are k^n = 36 of them, maps them to
the simplex by v = (y_1, y_2 - y_1, 6 - y_2) and P(v) = (v_1 + v_2 / 2, v_2 sqrt(3) / 2), and checks that each image
is a small triangle of the usual grid: its three sides have length 1. It also checks that the 36 images have the
total area of the large triangle, so that they cover it without overlap.
"""

import math

from mhb.figlib import figure, tint

K = 6
S3 = math.sqrt(3) / 2
CELLS = []
for z1 in range(-1, K + 1):
    for z2 in range(-1, K + 1):
        for pi in ((1, 2), (2, 1)):
            chain = [(z1, z2)]
            for c in pi:
                y = list(chain[-1])
                y[c - 1] += 1
                chain.append(tuple(y))
            if all(0 <= a <= b <= K for a, b in chain):
                CELLS.append((pi, chain))
assert len(CELLS) == K ** 2


def P(y):
    v = (y[0], y[1] - y[0], K - y[1])
    return (v[1] + v[2] / 2, v[2] * S3)


DX = 7.6  # the shift of the right panel
SC = 0.95  # the scale of the left panel


def Qy(y):
    return (y[0] * SC, y[1] * SC)


def Pv(y):
    x, h = P(y)
    return (DX + x, h)


def area(t):
    (a, b), (c, d), (e, f) = t
    return abs((c - a) * (f - b) - (e - a) * (d - b)) / 2


for pi, chain in CELLS:
    t = [P(y) for y in chain]
    for i in range(3):
        a, b = t[i], t[(i + 1) % 3]
        assert abs(math.dist(a, b) - 1) < 1e-12
assert abs(sum(area([P(y) for y in ch]) for _, ch in CELLS) - area([P((0, 0)), P((0, K)), P((K, K))])) < 1e-9

# two cells to shade, one of each kind, at the same place in both panels
SHADE = {((1, 2), (2, 4)): "series1", ((2, 1), (2, 4)): "series2"}

ALT = ("Left: the triangle 0 <= y_1 <= y_2 <= 6 in the plane with the axes y_1 and y_2, cut into 36 right triangles "
       "by the grid lines and the diagonals. Two of them, one of each kind, are shaded. Right: the triangle of the "
       "simplex V_6 cut into 36 small equilateral triangles; the two shaded cells appear again as two small "
       "triangles with a common side.")


@figure("c21-nfix-kuhn-cells", size=(4.9, 2.4), alt=ALT)
def kuhn_cells(p):
    p.view(-0.9, DX + 6.4, -0.7, 6.4)
    p.arrow((-0.3, 0), (6.6 * SC, 0), color="muted", width=0.5)
    p.arrow((0, -0.3), (0, 6.6 * SC), color="muted", width=0.5)
    p.label((6.6 * SC, 0), "y_1", pos="below", gap=3)
    p.label((0, 6.6 * SC), "y_2", pos="above", gap=2)
    for pi, chain in CELLS:
        key = (pi, chain[0])
        fill = tint(SHADE[key], 0.35) if key in SHADE else None
        p.polygon([Qy(y) for y in chain], fill=fill, color="ink", width=0.5)
        p.polygon([Pv(y) for y in chain], fill=fill, color="ink", width=0.5)
    for (pi, z), col in SHADE.items():
        p.point(Qy(z), r=1.5)
        p.point(Pv(z), r=1.5)
    p.label(Qy((2, 4)), "z", pos="above left", gap=3)
    p.label(Pv((2, 4)), "z", pos=150, gap=3)
    p.label(Qy((6, 0)), "6", pos="below", gap=3, size="footnotesize")
    p.segment(Qy((6, 0)), Qy((6, 6)), color="muted", width=0.4, dash="dashed")
    p.label(Qy((0, 6)), "6", pos="left", gap=3, size="footnotesize")
