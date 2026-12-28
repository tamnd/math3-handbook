"""G14, Chapter 12, fig:chgr-conics. The parabola y = x^2 and three circles x^2 + y^2 + (b-1)y + cx + d = 0."""

import math

from mhb.figlib import FULL, figure

# (b, d) with c = 0, and the roots of x^4 + b x^2 + d with their multiplicities
CASES = [((-1.8, 0.5184), {-1.2: 1, -0.6: 1, 0.6: 1, 1.2: 1}), ((-1.0, 0.0), {-1.0: 1, 0.0: 2, 1.0: 1}),
         ((-2.0, 1.0), {-1.0: 2, 1.0: 2})]
CIRCLES = []
for (b, d), roots in CASES:
    p = [1.0]                                  # the product of the factors x - r, highest power first
    for r, m in roots.items():
        for _ in range(m):
            p = [u - r * v for u, v in zip(p + [0.0], [0.0] + p)]
    assert sum(roots.values()) == 4 and all(abs(u - v) < 1e-12 for u, v in zip(p, (1, 0, b, 0, d)))
    y0, rr = (1 - b) / 2, ((1 - b) / 2) ** 2 - d
    CIRCLES.append((y0, math.sqrt(rr)))
    assert all(abs(x * x + (x * x - y0) ** 2 - rr) < 1e-12 for x in roots)
assert [round(y, 6) for y, _ in CIRCLES] == [1.4, 1.0, 1.5]

ALT = ("Three pictures of a parabola and a circle. In the first there are four common points, each with the number 1. In "
       "the second the circle touches the parabola at its lowest point, with the number 2, and there are two points with "
       "the number 1. In the third the circle touches the parabola in two points, each with the number 2.")


@figure("g14-chgr-conics", size=(FULL, 2.0), alt=ALT)
def conics(c):
    for dx, (y0, r), (_, roots) in zip((0, 4.1, 8.2), CIRCLES, CASES):
        c.curve([(dx + 1.7 * i / 40, (1.7 * i / 40) ** 2) for i in range(-40, 41)], color="series1", width=1.3)
        c.circle((dx, y0), r, color="series2", width=1.2)
        for x, m in roots.items():
            c.point((dx + x, x * x), color="ink", r=2.4)
            c.label((dx + x, x * x), str(m), pos="below" if x == 0 else ("right" if x > 0 else "left"), size="small", gap=6)
