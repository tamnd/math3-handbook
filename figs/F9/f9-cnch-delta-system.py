"""F9, Chapter 6, fig:cnch-delta-system. Six sets with the common root R and pairwise disjoint rests."""

import math

from mhb.figlib import FULL, figure, tint

R0 = 0.62                                       # the radius of the root
ROOT = [(-0.2, -0.16), (0.2, -0.16)]
RESTS = [2, 1, 3, 2, 1, 3]                      # the numbers of points of the six rests
SPOTS = {1: [(1.35, 0.0)], 2: [(1.1, 0.0), (1.65, 0.0)], 3: [(1.05, 0.0), (1.6, 0.17), (1.6, -0.17)]}
N = 40


def turn(p, k):
    a = k * math.pi / 3
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


def petal(k, half=0.42):
    """The rest of the k-th set: an arc of the root circle and a round end, inside the sector of 60 degrees."""
    b = 0.36                                    # half the angle of the arc on the root circle
    pts = [(R0 * math.cos(t), R0 * math.sin(t)) for t in (b - 2 * b * i / 10 for i in range(11))]
    x0, y0 = pts[-1]
    lower = [(x0 + (1.5 - x0) * i / 10, y0 - (half + y0) * math.sin(math.pi / 2 * i / 10)) for i in range(1, 11)]
    tip = [(1.5 + half * math.sin(t), -half * math.cos(t)) for t in (math.pi * i / N for i in range(1, N))]
    upper = [(x, -y) for x, y in reversed(lower)]
    return [turn(p, k) for p in pts + lower + tip + upper]


assert len(RESTS) == 6 and len(ROOT) == 2                      # the caption: six sets, a root with two points
for q in petal(0):                                             # so different petals are disjoint
    assert abs(math.atan2(q[1], q[0])) < math.pi / 6
assert all(math.hypot(*q) < R0 for q in ROOT)

ALT = ("A disc R in the middle with two points, and six petals around it that do not touch each other. The petals hold "
       "two, one, three, two, one and three points and have the labels A_1 to A_6 at their tips. The disc together "
       "with the petal of A_1 is shaded and has a thick border.")


@figure("f9-cnch-delta-system", size=(FULL * 0.85, 2.5), alt=ALT)
def delta_system(c):
    for k in range(1, 6):
        c.polygon(petal(k), color="muted", width=0.7)
    t = [0.36 + (2 * math.pi - 0.72) * i / 80 for i in range(81)]
    whole = petal(0)[10:] + [(R0 * math.cos(s), R0 * math.sin(s)) for s in t]
    c.polygon(whole, color="accent", width=1.2, fill=tint("accent", 0.85))
    c.circle((0, 0), R0, color="ink", width=0.8, fill=tint("accent", 0.7))
    c.label((0, 0.22), "R", pos="center", size="footnotesize")
    for p in ROOT:
        c.point(p, r=2.0)
    for k, m in enumerate(RESTS):
        for p in SPOTS[m]:
            c.point(turn(p, k), r=2.0)
        c.label(turn((2.18, 0), k), rf"A_{k + 1}", pos="center", size="footnotesize",
                color="accent" if k == 0 else "ink")
    c.label((2.45, 0), r"= R \cup (A_1 \setminus R)", pos="right", size="footnotesize", color="accent", gap=0)
