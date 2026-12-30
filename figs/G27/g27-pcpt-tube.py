"""G27, Chapter 2, fig:pcpt-tube. The tube in the proof that a paracompact space times a compact space is paracompact.

X is drawn as the horizontal interval [0, 10] and Y as the vertical interval [0, 4]. Three open boxes G_i x H_i
contain points of the slice {x} x Y, with x = 4.6. The program checks that each G_i contains x, that the open
intervals H_i cover the closed interval Y, and that O_x, the intersection of the G_i, contains x. Then the tube
O_x x Y lies in the union of the boxes: a point (u, v) of the tube has v in some H_i and u in O_x, inside G_i.
"""

from mhb.figlib import FULL, figure

X0 = 4.6
BOXES = [((3.4, 6.0), (-0.3, 1.7)), ((3.9, 5.3), (1.3, 2.9)), ((3.0, 5.6), (2.5, 4.3))]
Y = (0.0, 4.0)

for (g0, g1), (h0, h1) in BOXES:
    assert g0 < X0 < g1
ys = [Y[0] + k * 0.01 for k in range(401)]
assert all(any(h0 < y < h1 for _, (h0, h1) in BOXES) for y in ys)
O = (max(g[0] for g, _ in BOXES), min(g[1] for g, _ in BOXES))
assert O[0] < X0 < O[1]
for k in range(101):
    u = O[0] + (O[1] - O[0]) * (k + 0.5) / 101
    for y in ys:
        assert any(g0 < u < g1 and h0 < y < h1 for (g0, g1), (h0, h1) in BOXES)

ALT = ("A rectangle, the product of X, drawn horizontally, and Y, drawn vertically. A vertical segment marks the slice "
       "over a point x of X. Three overlapping open boxes of different widths, in three colours and with dashed "
       "edges, cover the slice from bottom to top. A narrower vertical strip over an interval O x around x, shaded, "
       "runs from the bottom to the top of the rectangle and lies inside the union of the three boxes.")

COLOURS = ["series1", "series2", "series3"]


@figure("g27-pcpt-tube", size=(FULL * 0.8, 1.9), panels=1, alt=ALT)
def plot(c):
    c.region([(O[0], Y[0]), (O[1], Y[0]), (O[1], Y[1]), (O[0], Y[1])], color="muted", k=0.8)
    c.polygon([(0, 0), (10, 0), (10, 4), (0, 4)], color="ink", width=0.8)
    for i, (((g0, g1), (h0, h1)), col) in enumerate(zip(BOXES, COLOURS)):
        h0c, h1c = max(h0, -0.15), min(h1, 4.15)
        c.polygon([(g0, h0c), (g1, h0c), (g1, h1c), (g0, h1c)], color=col, width=1.0, dash="dashed")
        c.label((g1, (h0c + h1c) / 2), rf"G_{i + 1} \times H_{i + 1}", pos="right", size="footnotesize",
                color=col)
    c.segment((X0, 0), (X0, 4), color="ink", width=1.2)
    c.point((X0, 0), "x", pos="below", size="footnotesize")
    c.segment((O[0], -0.55), (O[1], -0.55), color="ink", width=1.0)
    c.label((O[1], -0.55), "O_x", pos="right", size="footnotesize")
    c.label((10, 0), "X", pos="below right")
    c.label((0, 4), "Y", pos="left")
    c.view(-0.8, 11.0, -0.9, 4.5)
