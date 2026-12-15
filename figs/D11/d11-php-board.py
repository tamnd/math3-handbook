"""D11, Chapter 5, fig:php-board. The numbers 1 to 64 on a chessboard, and a path of neighbouring squares from 1 to 64.

The numbers are placed at random (seed 8). The path goes along the row of 1 and then along the column of 64, so it
has at most 7 + 7 = 14 steps. The method: the program builds the path, checks that its steps join neighbouring
squares and that there are at most 14 of them, and checks that the largest difference along the path is at least
63 / 14 = 4.5, so at least 5.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

R = random.Random(8)
NUMS = list(range(1, 65))
R.shuffle(NUMS)
AT = {NUMS[8 * r + k]: (r, k) for r in range(8) for k in range(8)}
VAL = {v: k for k, v in AT.items()}
(r1, c1), (r2, c2) = AT[1], AT[64]
PATH = [(r1, c) for c in range(c1, c2, 1 if c2 >= c1 else -1)] + \
       [(r, c2) for r in range(r1, r2 + (1 if r2 >= r1 else -1), 1 if r2 >= r1 else -1)]
assert PATH[0] == AT[1] and PATH[-1] == AT[64]
assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for p, q in zip(PATH, PATH[1:]))
STEPS = len(PATH) - 1
assert STEPS <= 14
DIFF = [abs(VAL[p] - VAL[q]) for p, q in zip(PATH, PATH[1:])]
BIG = max(range(STEPS), key=lambda i: DIFF[i])
assert DIFF[BIG] >= math.ceil(63 / STEPS) >= 5
assert sum(VAL[q] - VAL[p] for p, q in zip(PATH, PATH[1:])) == 63

S = 0.3
ALT = ("An eight by eight board with the numbers 1 to 64 in a random order. The squares holding 1 and 64 are "
       "outlined. A path of shaded squares goes from 1 along its row and then along the column of 64. The step of "
       "the path with the largest difference between neighbours is drawn as a thick arrow.")


def ctr(p):
    return (p[1] * S + S / 2, (7 - p[0]) * S + S / 2)


@figure("d11-php-board", size=(FULL, 2.6), alt=ALT)
def board(c):
    on = set(PATH)
    for (r, k), v in VAL.items():
        x, y = k * S, (7 - r) * S
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                  fill=tint("accent", 0.75) if (r, k) in on else "white")
        c.label((x + S / 2, y + S / 2), str(v), pos="center", size="scriptsize")
    for v in (1, 64):
        r, k = AT[v]
        x, y = k * S, (7 - r) * S
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="ink", width=1.2)
    c.polygon([(0, 0), (8 * S, 0), (8 * S, 8 * S), (0, 8 * S)], color="ink", width=0.8)
    p, q = ctr(PATH[BIG]), ctr(PATH[BIG + 1])
    c.arrow(((3 * p[0] + q[0]) / 4, (3 * p[1] + q[1]) / 4), ((p[0] + 3 * q[0]) / 4, (p[1] + 3 * q[1]) / 4),
            color="accent", width=1.4)
    c.text((8 * S + 0.3, 6 * S), f"the path has {STEPS} steps", pos="right", size="footnotesize")
    c.text((8 * S + 0.3, 5 * S), "from 1 to 64 it climbs 63, so some step", pos="right", size="footnotesize")
    c.text((8 * S + 0.3, 4.3 * S), f"climbs at least 63/{STEPS}; here {VAL[PATH[BIG]]} to "
           f"{VAL[PATH[BIG + 1]]}", pos="right", size="footnotesize")
