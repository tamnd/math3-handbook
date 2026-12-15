"""S12, Chapter 11, fig:cyl-opening. Two stacks of 12 equal coins. The first stack stands straight; the second leans,
because each coin is pushed a little to the right of the coin under it.

Method: each coin is an upright cylinder of radius 1 and height 0.14 drawn with s12kit_cyl.cylinder(), from the
bottom coin up, so that a coin covers the coin under it. In the leaning stack coin k is moved by k * 0.08 along the
page direction to the right. The code checks that both stacks have the same height and the same number of coins, so
the same metal: the question of the opening.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import E1, cylinder, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, R, T, PUSH = 12, 1.0, 0.14, 0.08
SIDE = E1[:2] / (E1[0] ** 2 + E1[1] ** 2) ** 0.5
straight = [(0.0, 0.0, k * T) for k in range(N)]
leaning = [(4.2 * SIDE[0] + k * PUSH * SIDE[0], 4.2 * SIDE[1] + k * PUSH * SIDE[1], k * T) for k in range(N)]
assert len(straight) == len(leaning) == N
assert abs(straight[-1][2] - leaning[-1][2]) < 1e-12


@figure("s12-cyl-opening", size=(WIDE * 0.8, 1.6), alt="Two stacks of twelve equal coins. The left stack stands straight up. The right stack leans to the right, because each coin sits a little to the right of the coin under it. Both stacks have the same height.")
def opening(c):
    for p in straight:
        cylinder(c, p, R, T, hidden=False)
    for p in leaning:
        cylinder(c, p, R, T, hidden=False)
    c.text(proj((0, 0, 0)) + (0, -0.45), "straight", pos="below")
    c.text(proj(leaning[0]) + (0.45, -0.45), "leaning", pos="below")
