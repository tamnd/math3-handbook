"""T1, Chapter 8, fig:pell-composition. The map (x, y) -> (3x + 4y, 2x + 3y) on the hyperbola x^2 - 2y^2 = 1.

Multiplication by 3 + 2 sqrt(2) sends x + y sqrt(2) to (3x + 4y) + (2x + 3y) sqrt(2). It keeps the norm, so it
moves the lattice points of the right branch one step up: (17, -12) -> (3, -2) -> (1, 0) -> (3, 2) -> (17, 12).
"""

import math

from mhb.figlib import WIDE, figure


def step(p):
    x, y = p
    return (3 * x + 4 * y, 2 * x + 3 * y)


PTS = [(17, -12)]
while len(PTS) < 5:
    PTS.append(step(PTS[-1]))
assert PTS == [(17, -12), (3, -2), (1, 0), (3, 2), (17, 12)]
assert all(x * x - 2 * y * y == 1 for x, y in PTS)

ALT = ("The right branch of the hyperbola x^2 - 2y^2 = 1 for y from -13 to 13, with the five lattice points (17, "
       "-12), (3, -2), (1, 0), (3, 2) and (17, 12). Arrows just to the left of the branch lead from each point to "
       "the next, the image under (x, y) -> (3x + 4y, 2x + 3y).")


@figure("t1-pell-composition", size=(WIDE, 3.0), alt=ALT)
def plot(c):
    c.view(-0.8, 20, -14, 14)
    c.axes(0, 18, -13, 13, xlabel="x", ylabel="y", xticks=[5, 10, 15], yticks=[-10, -5, 5, 10], over=0.6)
    ys = [-13 + i * 26 / 300 for i in range(301)]
    c.curve([(math.sqrt(1 + 2 * y * y), y) for y in ys if math.sqrt(1 + 2 * y * y) <= 18.6], color="series1")
    for p, q in zip(PTS, PTS[1:]):
        # an arc just inside the branch, from p towards q
        y0, y1 = p[1] + 0.5, q[1] - 0.5
        arc = [(math.sqrt(1 + 2 * y * y) - 1.1, y) for y in [y0 + i * (y1 - y0) / 60 for i in range(61)]]
        c.path(arc, color="series2", width=0.7, arrow="->", smooth=True)
    for (x, y), pos in zip(PTS, ["right", "right", "right", "right", "right"]):
        c.point((x, y), color="series1", label=f"({x}, {y})", pos=pos, size="scriptsize")
