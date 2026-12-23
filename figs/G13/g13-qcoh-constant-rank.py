"""G13, Chapter 8, fig:qcoh-constant-rank. A locally free family of lines, and a family with one larger fibre."""

import math

from mhb.figlib import FULL, figure, tint

N, STEP, SHIFT, JUMP = 9, 0.5, 6.0, 4
RANKS = [2 if k == JUMP else 1 for k in range(N)]
assert RANKS.count(2) == 1

ALT = ("Two horizontal lines with nine points each. Left, one short segment goes through each point, and the direction changes "
       "slowly. Below the points stands the number 1. Right, a vertical segment goes through each point but the one in the "
       "middle. There is a small plane, with the number 2 below it.")


@figure("g13-qcoh-constant-rank", size=(FULL, 1.75), alt=ALT)
def constant_rank(c):
    end = STEP * (N - 1)
    for s in (0, SHIFT):
        c.segment((s - 0.45, 0), (s + end + 0.45, 0), color="ink", width=1.0, layer=0)
        c.label((s + end + 0.5, 0), "X", pos="right", gap=4, size="footnotesize")
    for k in range(N):
        x = STEP * k
        a = math.radians(115 - 50 * k / (N - 1))
        dx, dy = 0.75 * math.cos(a), 0.75 * math.sin(a)
        c.segment((x - dx, -dy), (x + dx, dy), color="accent", width=1.8)
        c.point((x, 0), color="ink", r=1.8)
        c.label((x, -1.2), "1", pos="center", size="footnotesize")
        x += SHIFT
        if k == JUMP:
            c.path([(x - 0.3, -1.0), (x + 0.3, -0.5), (x + 0.3, 1.0), (x - 0.3, 0.5)], color="accent", width=1.0, closed=True,
                   fill=tint("accent", 0.65), layer=1)
        else:
            c.segment((x, -0.75), (x, 0.75), color="accent", width=1.8)
        c.point((x, 0), color="ink", r=1.8)
        c.label((x, -1.2), str(RANKS[k]), pos="center", size="footnotesize")
    c.label((-0.75, -1.2), r"\operatorname{rk}_x", pos="left", size="footnotesize", gap=0)
