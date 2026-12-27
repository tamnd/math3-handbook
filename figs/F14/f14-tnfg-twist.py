"""F14, Chapter 10, fig:tnfg-twist. The points of the algebras K[y]/(y^2 - d) for d = 1 and d = 2 over Q.

The program checks that y^2 = 2 has no solution with a numerator and a denominator up to 200, and computes the points.
"""

import math

from mhb.figlib import FULL, figure, style

assert not any(m * m == 2 * n * n for n in range(1, 201) for m in range(1, 401))
assert (-1) ** 2 == 1 == 1 ** 2

ALT = ("Two pictures of the parabola of the squares y^2 over an axis of y with the marks -1, 0 and 1. Left: the horizontal "
       "line at height 1 meets the parabola in two filled points, over y = -1 and y = 1. Right: the horizontal line at "
       "height 2 meets it in two hollow points, over minus the root of 2 and the root of 2.")


@figure("f14-tnfg-twist", size=(FULL, 2.0), alt=ALT)
def twist(a):
    for x, d, names in ((0.0, 1, ("-1", "1")), (4.8, 2, (r"-\sqrt{2}", r"\sqrt{2}"))):
        r = math.sqrt(d)
        a.path([(x - 1.9, 0), (x + 1.95, 0)], color="muted", width=style.AXIS, arrow="->")
        a.label((x + 1.95, 0), "y", pos="right", size="small", color="muted")
        n = 60
        a.path([(x - 1.62 + 3.24 * k / n, (-1.62 + 3.24 * k / n) ** 2) for k in range(n + 1)], color="ink",
               width=style.VECTOR, smooth=True)
        a.path([(x - 1.9, d), (x + 1.9, d)], color="accent", width=style.VECTOR)
        a.label((x + 1.9, d), f"y^2 = {d}", pos="right", size="small", color="accent")
        for k in (-1, 0, 1):
            a.tick((x + k, 0), color="muted")
            if d == 2 or k == 0:
                a.label((x + k, 0), str(k), pos="below", size="footnotesize", color="muted")
        for s, name in zip((-1, 1), names):
            a.path([(x + s * r, d), (x + s * r, 0)], color="accent", width=style.CTRL, dash="dashed")
            a.point((x + s * r, d), color="accent", hollow=d == 2, r=2.4)
            a.label((x + s * r, 0), name, pos="below", size="footnotesize", color="accent")
