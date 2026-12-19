"""N3, Chapter 11, fig:bder-implicit.

The zero set of F(x, y) = x^2 + y^2 - 1, the unit circle. At (0.6, 0.8) the partial derivative D_2 F = 2y = 1.6 is not
0, and in the box (0.2, 0.85) x (0.45, 1.15) the zero set is the graph of g(x) = sqrt(1 - x^2), with g'(0.6) =
-0.6/0.8 = -0.75. At (1, 0) the partial derivative D_2 F is 0. Each box about (1, 0) meets the circle in two arcs
y = +-sqrt(1 - x^2) for x < 1 and in nothing for x > 1, so the zero set is not a graph over x there.

The method: the program checks that the circle meets each vertical line x = c, 0.2 < c < 0.85, in one point of the box,
and the slope -x/y of the tangent.
"""

import math

from mhb.figlib import FULL, figure

BOX = (0.2, 0.85, 0.45, 1.15)
for i in range(1, 80):
    c = BOX[0] + (BOX[1] - BOX[0]) * i / 80
    ys = [y for y in (math.sqrt(1 - c * c), -math.sqrt(1 - c * c)) if BOX[2] < y < BOX[3]]
    assert len(ys) == 1
T = [2 * math.pi * i / 240 for i in range(241)]
G = [(BOX[0] + 0.65 * i / 100, math.sqrt(1 - (BOX[0] + 0.65 * i / 100) ** 2)) for i in range(101)]
ALT = ("The unit circle in the plane. A shaded box around the point (0.6, 0.8) contains one arc of the circle, "
       "drawn thick, with a short tangent line at the point. A second, dashed box around (1, 0) contains two arcs "
       "that meet at (1, 0), where the tangent is vertical.")


@figure("n3-bder-implicit", size=(FULL * 0.5, 2.3), alt=ALT)
def implicit(c):
    c.view(-1.35, 1.8, -1.3, 1.5)
    c.region([(BOX[0], BOX[2]), (BOX[1], BOX[2]), (BOX[1], BOX[3]), (BOX[0], BOX[3])], color="accent")
    c.axes(-1.2, 1.5, -1.2, 1.38, xlabel="x", ylabel="y", xticks=[-1], yticks=[-1, 1], over=0.1,
           xticklabels=[""], yticklabels=["", ""])
    # The circle runs through the ticks, so their labels sit outside it.
    c.label((-1, 0), "-1", pos="below left", size="footnotesize")
    c.label((0, -1), "-1", pos="below left", size="footnotesize")
    c.label((0, 1), "1", pos="above left", size="footnotesize")
    c.curve([(math.cos(t), math.sin(t)) for t in T], color="ink", width=0.8)
    c.curve(G, color="accent", width=1.4)
    c.segment((0.6 - 0.35, 0.8 + 0.75 * 0.35), (0.6 + 0.35, 0.8 - 0.75 * 0.35), color="muted", width=0.5)
    c.point((0.6, 0.8), r"(0.6, 0.8)", pos="above right", size="scriptsize")
    c.polygon([(0.75, -0.3), (1.25, -0.3), (1.25, 0.3), (0.75, 0.3)], color="muted", width=0.5, dash="dashed")
    c.point((1, 0))
    c.label((1.25, -0.3), r"(1, 0)", pos="below", size="scriptsize")
