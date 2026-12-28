"""G14, Chapter 12, fig:chgr-moves. The circle C: x^2 + y^2 = 1 and the conics x^2 + y^2 - 1 + e G = 0.

For each G two values of e are drawn. All these conics meet C in the four zeros of G on C.
"""

import math

from mhb.figlib import FULL, figure

STEPS = (0.3, 0.6)
S = math.sqrt(0.5)


def ellipse(e, turn, n=145):
    """Points of (1 + e) u^2 + (1 - e) v^2 = 1, turned by an angle of `turn` degrees."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / (n - 1)
        u, v = math.cos(a) / math.sqrt(1 + e), math.sin(a) / math.sqrt(1 - e)
        pts.append((c * u - s * v, s * u + c * v))
    return pts


# G = x^2 - y^2 and H = 2xy with their zeros on the circle
MOVES = [("G = x^2 - y^2", lambda x, y: x * x - y * y, 0, [(S, S), (-S, S), (-S, -S), (S, -S)]),
         ("H = 2xy", lambda x, y: 2 * x * y, 45, [(1, 0), (0, 1), (-1, 0), (0, -1)])]
for _, g, turn, zeros in MOVES:
    for e in STEPS:
        assert all(abs(x * x + y * y - 1 + e * g(x, y)) < 1e-12 for x, y in ellipse(e, turn))
    assert len(set(zeros)) == 4 and all(abs(g(x, y)) < 1e-12 and abs(x * x + y * y - 1) < 1e-12 for x, y in zeros)

ALT = ("Two pictures of the same circle C. Left: two upright ellipses, one near the circle and one farther away, meet "
       "the circle in the same four points on the diagonals. Right: two ellipses along a diagonal meet the circle in "
       "its four points on the coordinate directions.")


@figure("g14-chgr-moves", size=(FULL, 2.4), alt=ALT)
def moves(c):
    for dx, (name, _, turn, zeros) in zip((0, 3.7), MOVES):
        for e in STEPS:
            c.curve([(dx + x, y) for x, y in ellipse(e, turn)], color="series2", width=0.9)
        c.circle((dx, 0), 1, color="series1", width=1.5)
        for x, y in zeros:
            c.point((dx + x, y), color="ink", r=2.6)
        c.label((dx, -1.65), name, pos="below", size="small")
        c.label((dx, 0), "C", pos="center", color="series1")
