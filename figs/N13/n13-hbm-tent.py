"""N13, Chapter 7, fig:hbm-tent. The tent over an interval, and the choice of intervals in the proof of thm:hbm-carleson.

Right: 24 points (y, t) of a set E. The program repeats the choice of the proof: it takes a point with t >= (2/3) sup t, removes
all points whose shadow meets the shadow of the chosen point, and so on. It checks that the chosen shadows are disjoint and that
each point of E lies in the tent over one of the intervals of four times the length.
"""

import random

from mhb.figlib import FULL, figure

R = random.Random(11)
E = []
for y0, t0 in ((1.6, 0.62), (5.0, 0.9), (8.6, 0.45)):
    for _ in range(8):
        E.append((y0 + R.uniform(-0.8, 0.8), t0 * R.uniform(0.3, 1)))
REST, CHOSEN = list(E), []
while REST:
    top = max(t for _, t in REST)
    pick = next(p for p in REST if p[1] >= 2 / 3 * top)
    CHOSEN.append(pick)
    REST = [p for p in REST if abs(p[0] - pick[0]) >= p[1] + pick[1]]
for i, (y, t) in enumerate(CHOSEN):
    assert all(abs(y - z) >= t + s for z, s in CHOSEN[:i])
assert all(any(abs(y - z) + t <= 4 * s for z, s in CHOSEN) for y, t in E)

ALT = ("Left: a gray triangle, the tent, stands over an interval B on a line. From a point (y, t) in it two dashed lines go down "
       "to the ends of a shorter interval inside B. Right: many small points, a few small dark triangles over disjoint "
       "intervals, and large triangles around them that cover all points.")


def tent(x, r):
    return [(x - r, 0), (x + r, 0), (x, r)]


@figure("n13-hbm-tent", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="equal", ratios=(1, 1.5), alt=ALT)
def tents(left, right):
    left.view(-2.4, 2.4, -0.5, 2.3)
    left.region(tent(0, 2), color="ink", k=0.88)
    left.polygon(tent(0, 2), color="ink", width=0.7)
    left.segment((-2.4, 0), (2.4, 0), color="ink", width=0.6)
    left.segment((-2, 0), (2, 0), color="accent", width=1.8)
    y, t = 0.45, 0.9
    assert abs(y) + t <= 2
    for s in (-t, t):
        left.segment((y, t), (y + s, 0), color="ink", width=0.7, dash="dashed")
    left.point((y, t), color="ink", r=1.8)
    left.label((-0.12, 1.0), "(y, t)", pos="center", size="scriptsize")
    left.label((y - t, 0), "y - t", pos="below", size="scriptsize", gap=3)
    left.label((y + t, 0), "y + t", pos="below", size="scriptsize", gap=3)
    left.label((-1.6, 0), "B", pos="below", size="scriptsize", gap=3)
    right.view(-0.6, 11.4, -0.6, 3.7)
    for x, r in CHOSEN:
        right.polygon(tent(x, 4 * r), color="muted", width=0.7)
    for x, r in CHOSEN:
        right.region(tent(x, r), color="accent", k=0.6)
        right.segment((x - r, 0), (x + r, 0), color="accent", width=1.8)
    right.segment((-0.6, 0), (11.4, 0), color="ink", width=0.6)
    for p in E:
        right.point(p, color="ink", r=0.8)
    left.caption = "the tent over $B$"
    right.caption = "the chosen intervals"
