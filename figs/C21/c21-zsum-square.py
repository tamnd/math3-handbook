"""C21, Chapter 2, fig:zsum-square. The game (x - y)^2 on the square against a pure strategy y of player 2.

The law mu that puts 1/2 on each of 0 and 1 gets G(y) = (y^2 + (1 - y)^2)/2 = 1/4 + (y - 1/2)^2. The best reply of
player 1 to y gets max(y^2, (1 - y)^2), since (x - y)^2 is convex in x and so is largest at an end of [0, 1]. The
program checks both formulas on a grid, and checks that both curves are at least 1/4 with equality only at y = 1/2.
"""

from fractions import Fraction as F

from mhb.figlib import figure

u = lambda x, y: (x - y) ** 2
G = lambda y: F(1, 4) + (y - F(1, 2)) ** 2
H = lambda y: max(y * y, (1 - y) ** 2)
xs = [F(k, 200) for k in range(201)]
for y in xs:
    assert (u(F(0), y) + u(F(1), y)) / 2 == G(y)
    assert max(u(x, y) for x in xs) == H(y)
    assert G(y) >= F(1, 4) and H(y) >= F(1, 4)
    assert (G(y) == F(1, 4)) == (y == F(1, 2)) == (H(y) == F(1, 4))

ALT = ("A graph over y from 0 to 1 with heights from 0 to 1. The ink curve max(y^2, (1 - y)^2) falls from 1 to 1/4 "
       "at y = 1/2 and rises again to 1, with a corner at y = 1/2. The accent parabola 1/4 + (y - 1/2)^2 goes from "
       "1/2 down to 1/4 and back to 1/2. A dashed line marks the height 1/4, and both curves touch it at y = 1/2.")


@figure("c21-zsum-square", size=(3.4, 2.4), aspect="auto", alt=ALT)
def square(p):
    p.axes(0, 1, 0, 1.05, xlabel="y", ylabel="", xticks=(0, 0.5, 1), yticks=(0.25, 0.5, 1),
           xticklabels=("0", r"\tfrac12", "1"), yticklabels=(r"\tfrac14", r"\tfrac12", "1"), over=0.04)
    p.segment((0, 0.25), (1, 0.25), color="ink", width=0.7, dash="dashed")
    p.function(lambda y: max(y * y, (1 - y) ** 2), 0, 1, color="ink", width=1.1)
    p.function(lambda y: 0.25 + (y - 0.5) ** 2, 0, 1, color="accent", width=1.4)
    p.point((0.5, 0.25), r=1.8)
    p.label((0.85, 0.85 ** 2), r"\max_x (x - y)^2", pos="left", gap=4, size="footnotesize")
    p.label((0.9, 0.25 + 0.4 ** 2), r"G_\mu", pos="below right", color="accent", gap=3, size="footnotesize")
