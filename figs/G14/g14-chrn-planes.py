"""G14, Chapter 13, fig:chrn-planes. Planes V_1, V_2 and W in A^4, drawn as lines, before and after a move of W."""

from mhb.figlib import FULL, figure

# V: (xz, xw, yz, yw), and W: x = z + a, y = w + b with the coordinates z, w on W


def on_v(p):
    x, y, z, w = p
    return x * z == x * w == y * z == y * w == 0


a, b = 1, 2
assert on_v((0, 0, -a, -b)) and on_v((a, b, 0, 0)) and on_v((0, 0, 0, 0))
grid = [(z + a, w + b, z, w) for z in range(-4, 5) for w in range(-4, 5)]
assert [p for p in grid if on_v(p)] == [(0, 0, -a, -b), (a, b, 0, 0)]
# for a = b = 0 the ideal is (z^2, zw, w^2): the monomials that remain are 1, z and w
rest = [(i, j) for i in range(4) for j in range(4) if i + j < 2]
assert len(rest) == 3

ALT = ("Left: two crossing lines V1 and V2 and a third line W through the same point, which has the number 3. Right: the line W "
       "is moved to the side. It meets V1 in one point and V2 in another point, each with the number 1.")


@figure("g14-chrn-planes", size=(FULL, 2.2), alt=ALT)
def planes(c):
    for x0, d in ((0.0, 0.0), (7.4, 0.8)):
        c.segment((x0 - 1.7, -1.7), (x0 + 1.7, 1.7), color="ink", width=1.4)
        c.segment((x0 - 1.7, 1.7), (x0 + 1.7, -1.7), color="ink", width=1.4)
        c.segment((x0 + d, -1.9), (x0 + d, 1.9), color="series1", width=1.6)
        c.label((x0 - 1.7, -1.7), "V_1", pos="left")
        c.label((x0 - 1.7, 1.7), "V_2", pos="left")
        c.label((x0 + d, 1.9), "W", pos="above", color="series1")
        pts = [(x0, 0.0)] if d == 0 else [(x0 + d, d), (x0 + d, -d)]
        for p in pts:
            c.point(p, color="series2", r=2.8)
            c.label(p, "3" if d == 0 else "1", pos="right", color="series2", gap=9)
    c.arrow((3.0, 0), (4.4, 0), width=0.9)
