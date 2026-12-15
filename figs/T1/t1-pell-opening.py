"""T1, Chapter 8, fig:pell-opening. The hyperbolas x^2 - 2y^2 = 1 and x^2 - 2y^2 = -1 with their lattice points.

The convergents 1/1, 3/2, 7/5, 17/12 of sqrt(2) lie alternately on the two hyperbolas. The program checks the
norms and draws both branches for 0 <= y <= 5.9; the next point (17, 12) is off the picture.
"""

import math

from mhb.figlib import WIDE, figure

ONE = [(1, 0), (3, 2), (17, 12)]
MINUS = [(1, 1), (7, 5)]
assert all(x * x - 2 * y * y == 1 for x, y in ONE)
assert all(x * x - 2 * y * y == -1 for x, y in MINUS)

ALT = ("The first quarter of the plane with x from 0 to 8.6 and y from 0 to 5.9. Two hyperbolas rise close to the "
       "line y = x / sqrt 2: x^2 - 2y^2 = 1 in blue, through the lattice points (1, 0) and (3, 2), and "
       "x^2 - 2y^2 = -1 in orange, through (1, 1) and (7, 5).")


@figure("t1-pell-opening", size=(WIDE, 2.9), alt=ALT)
def plot(c):
    c.view(-0.5, 9.2, -0.5, 6.3)
    c.axes(0, 8.6, 0, 5.9, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8], yticks=[2, 4], over=0.3)
    c.segment((0, 0), (8.4, 8.4 / math.sqrt(2)), color="muted", width=0.5, dash="dashed")
    ys = [i * 5.9 / 300 for i in range(301)]
    c.curve([(math.sqrt(1 + 2 * y * y), y) for y in ys if math.sqrt(1 + 2 * y * y) <= 8.5], color="series1")
    c.curve([(math.sqrt(2 * y * y - 1), y) for y in ys if y >= 1 / math.sqrt(2) and 2 * y * y - 1 <= 72], color="series2")
    for (x, y), pos in zip(ONE[:2], ["above right", "below right"]):
        c.point((x, y), color="series1", label=f"({x}, {y})", pos=pos, size="scriptsize")
    for (x, y), pos in zip(MINUS, ["above left", "above left"]):
        c.point((x, y), color="series2", label=f"({x}, {y})", pos=pos, size="scriptsize")
    c.label((4.6, 4.3), "x^2 - 2y^2 = -1", pos="above left", size="scriptsize", color="series2")
    c.label((7.6, 4.6), "x^2 - 2y^2 = 1", pos="below right", size="scriptsize", color="series1")
