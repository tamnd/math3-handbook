"""T5, Chapter 1, fig:labs-same-ring. The levels v = n of a discrete valuation as rings around 0.

The disc v >= n is drawn with a radius that falls by one factor from level to level. The program checks that the discs
are nested in the order of n.
"""

import math

from mhb.figlib import FULL, figure, tint

LEVELS = [-2, -1, 0, 1, 2]
RADIUS = {n: 1.75 * 0.72 ** (n + 2) for n in LEVELS}
assert all(RADIUS[n] > RADIUS[n + 1] for n in LEVELS[:-1])
assert math.isclose(RADIUS[0] / RADIUS[1], RADIUS[1] / RADIUS[2])

ALT = ("Five circles with one center, for v at least minus 2, minus 1, 0, 1 and 2, the last one the smallest. The disc v "
       "at least 0 is the ring O_K, and the disc v at least 1 inside it is the ideal m_K. The band between these two "
       "is filled and holds the units.")


@figure("t5-labs-same-ring", size=(FULL * 0.85, 2.9), alt=ALT)
def plot(c):
    c.view(-1.8, 3.6, -1.85, 1.85)
    for n in LEVELS:
        fill = {0: tint("accent", 0.6), 1: tint("accent", 0.88)}.get(n)
        c.circle((0, 0), RADIUS[n], color="accent" if n in (0, 1) else "muted", width=1.2 if n in (0, 1) else 0.6,
                 fill=fill)
    c.point((0, 0), "0", pos="right", color="ink", r=1.3)
    for n in LEVELS[:-1]:
        y = -(RADIUS[n] + RADIUS[n + 1]) / 2
        c.label((0, y), f"v = {n}", pos="center", size="scriptsize", color="ink" if n >= 0 else "muted")
    t = math.radians(38)
    for y, r, name in ((1.35, RADIUS[0], r"\mathcal{O}_K:\ v \geq 0"),
                       (0.55, (RADIUS[0] + RADIUS[1]) / 2, r"\mathcal{O}_K^\times:\ v = 0"),
                       (-0.25, RADIUS[1], r"\mathfrak{m}_K:\ v \geq 1")):
        s = t if y > 1 else (math.radians(14) if y > 0 else math.radians(-12))
        c.segment((r * math.cos(s), r * math.sin(s)), (2.0, y), color="ink", width=0.5)
        c.point((r * math.cos(s), r * math.sin(s)), color="ink", r=1.2)
        c.label((2.0, y), name, pos="right", size="footnotesize")
