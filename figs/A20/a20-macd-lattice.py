"""A20, Chapter 8, fig:macd-lattice. The points E(j) = (T_j, T_{j-1}), T_j = j(j + 1)/2, for |j| <= 4: the points
rho - w(rho) of affine sl2. Checked: the step rho - r_i w rho = alpha_i + r_i(rho - w rho) maps E(j) to E(1 - j) for
r_0 and to E(-1 - j) for r_1; the r_0 steps are horizontal and the r_1 steps vertical; E is injective; and every
point lies on the parabola (a - b)^2 = a + b."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402


def T(j):
    return j * (j + 1) // 2


def E(j):
    return (T(j), T(j - 1))


def step(i, p):
    a, b = p
    return (2 * b - a + 1, b) if i == 0 else (a, 2 * a - b + 1)


J = range(-4, 5)
for j in range(-12, 13):
    assert step(0, E(j)) == E(1 - j) and step(1, E(j)) == E(-1 - j)
    assert step(0, E(j))[1] == E(j)[1] and step(1, E(j))[0] == E(j)[0]
    a, b = E(j)
    assert (a - b) ** 2 == a + b
assert len({E(j) for j in range(-50, 51)}) == 101

# the path ... 3 -r0- (-2) -r1- 1 -r0- 0 -r1- (-1) -r0- 2 -r1- (-3) -r0- 4
ORDER = [-4, 3, -2, 1, 0, -1, 2, -3, 4]
for x, y in zip(ORDER, ORDER[1:]):
    assert y in (1 - x, -1 - x)
PTS = {j: E(j) for j in J}
assert sorted(PTS.values()) == sorted([(6, 3), (1, 3), (1, 0), (0, 0), (0, 1), (3, 1), (3, 6), (10, 6), (6, 10)])

ALT = ("A grid of degrees (a, b) from 0 to 10. Nine points on the parabola (a - b)^2 = a + b, each marked with its "
       "value of j: 0 at (0, 0), 1 at (1, 0), -1 at (0, 1), -2 at (1, 3), 2 at (3, 1), 3 at (6, 3), -3 at (3, 6), "
       "4 at (10, 6) and -4 at (6, 10). Points with j even are filled, points with j odd are hollow. A path joins "
       "them in the order -4, 3, -2, 1, 0, -1, 2, -3, 4 with alternating horizontal and vertical steps.")


@figure("a20-macd-lattice", size=(FULL, 3.2), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.0, 11.6, -1.0, 11.6)
    c.grid(0, 11, 0, 11, step=1.0)
    tm = (-1 + math.sqrt(1 + 8 * 11)) / 2   # the parabola ends on the edge a = 11 of the grid (b = 11 at -tm)
    c.curve([(t * (t + 1) / 2, t * (t - 1) / 2) for t in [-tm + 2 * tm * k / 200 for k in range(201)]],
            color="muted", width=0.6)
    c.path([PTS[j] for j in ORDER], color="accent", width=1.0)
    for j, p in PTS.items():
        c.point(p, r=2.2, hollow=(j % 2 != 0))
        pos = "below right" if p[0] > p[1] else "above left"
        if p == (0, 0):
            pos = "below left"
        c.label(p, str(j), pos=pos, size="scriptsize", halo=True)
    c.label((11.3, -0.6), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.6, 11.3), "b", pos="center", size="scriptsize", color="muted")
