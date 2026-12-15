"""T1, Chapter 9, fig:dio-mordell. The curve y^2 = x^3 - 2 with its integer points (3, 5) and (3, -5).

The curve is drawn for 2^(1/3) <= x <= 4.2. The program checks by search that the only integer points with
|y| <= 10^4 have x = 3, and draws the grid points nearby to show how the curve passes between them.
"""

import math

from mhb.figlib import HALF, figure

PTS = [(x, y) for y in range(-10000, 10001) for x in [round((y * y + 2) ** (1 / 3))] if x ** 3 - 2 == y * y]
assert PTS == [(3, -5), (3, 5)]
X0 = 2 ** (1 / 3)

ALT = ("The curve y^2 = x^3 - 2 for x from the cube root of 2 to 4.2, symmetric in the x-axis, with the integer "
       "grid points for x from 1 to 4 and y from -8 to 8 as faint dots. The curve passes through the grid points "
       "(3, 5) and (3, -5) only.")


@figure("t1-dio-mordell", size=(HALF + 0.3, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-0.3, 4.6, -8.8, 8.8, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4], yticks=[-5, 5], over=0.2,
           grid=False)
    for x in range(1, 5):
        for y in [v for v in range(-8, 9) if v]:
            c.point((x, y), color="muted", r=0.6)
    xs = [X0 + (4.2 - X0) * (i / 300) ** 2 for i in range(301)]
    up = [(x, math.sqrt(max(x ** 3 - 2, 0))) for x in xs]
    c.curve([(x, -y) for x, y in reversed(up)] + up, color="accent")
    c.point((3, 5), color="accent", label="(3, 5)", pos="left", size="scriptsize")
    c.point((3, -5), color="accent", label="(3, -5)", pos="left", size="scriptsize")
