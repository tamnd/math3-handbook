"""T2, Chapter 6, fig:fcls-cubes. The curves x^2 + 13 = y^3 and x^2 + 74 = y^3 with their integer points.

The y-axis is horizontal. The program searches all integers y up to 20000 and finds only the points of the theorem.
"""

import math

from mhb.figlib import FULL, figure


def solutions(d):
    out = []
    for y in range(1, 20001):
        n = y ** 3 - d
        if n >= 0 and math.isqrt(n) ** 2 == n:
            out.append((math.isqrt(n), y))
    return out


assert solutions(13) == [(70, 17)] and solutions(74) == [(985, 99)]
DATA = ((13, 70, 17, 20, 90, (5, 10, 15), (-50, 50)), (74, 985, 99, 116, 1250, (25, 50, 75, 100), (-500, 500)))

ALT = ("Two panels. Each shows a curve that opens to the right and is symmetric to the horizontal axis. Left, d = 13: the "
       "points (17, 70) and (17, -70) are marked. Right, d = 74: the points (99, 985) and (99, -985) are marked.")


@figure("t2-fcls-cubes", size=(FULL * 0.95, 2.6), panels=2, alt=ALT, aspect="auto")
def plot(*cs):
    for c, (d, x, y, ym, xm, yt, xt) in zip(cs, DATA):
        c.axes(0, ym, -xm, xm, xlabel="y", ylabel="x", xticks=yt, yticks=xt, over=0.4)
        root = d ** (1 / 3)
        t = [k / 80 for k in range(81)]
        ys = [root + (ym - root) * u * u for u in t]
        half = [(v, math.sqrt(max(v ** 3 - d, 0))) for v in ys]
        assert half[-1][1] <= xm
        c.path([(v, -w) for v, w in reversed(half)] + half[1:], color="accent", width=1.2)
        c.point((y, x), color="ink", r=2.0)
        c.point((y, -x), color="ink", r=2.0)
        c.label((y, x), f"({y}, {x})", pos="left", size="footnotesize", gap=5)
        c.label((y, -x), f"({y}, -{x})", pos="left", size="footnotesize", gap=5)
        c.caption = f"$x^2 + {d} = y^3$"
