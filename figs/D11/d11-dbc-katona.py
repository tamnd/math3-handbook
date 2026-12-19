"""D11, Chapter 6, fig:dbc-katona. Katona's circle for n = 7 and k = 3.

Seven numbers sit around a circle. An arc is a set of k = 3 consecutive places, and there are 7 arcs. The figure
draws the arc A = {0, 1, 2} and the arcs that meet it: those that start at 1 or 2 and those that end at 0 or 1. They
fall into k - 1 = 2 pairs of disjoint arcs, so an intersecting family of arcs that holds A holds at most one arc of
each pair, and at most k = 3 arcs in all. The method: the program lists the arcs, checks that exactly 2(k - 1) = 4
arcs other than A meet A, that the pairs (end at i - 1, start at i) are disjoint for n >= 2k, and that the arcs
through the place 2 form an intersecting family of size 3.
"""

import math

from mhb.figlib import FULL, figure, tint

N, K = 7, 3
ARCS = [frozenset((s + j) % N for j in range(K)) for s in range(N)]
A = ARCS[0]
MEET = [B for B in ARCS if B != A and B & A]
assert len(MEET) == 2 * (K - 1)
PAIRS = [(ARCS[(i - K) % N], ARCS[i]) for i in range(1, K)]       # ends at i - 1, starts at i
assert all(not (P & Q) for P, Q in PAIRS) and {B for pq in PAIRS for B in pq} == set(MEET)
STAR = [B for B in ARCS if 2 in B]
assert len(STAR) == K and all(P & Q for P in STAR for Q in STAR)

ALT = ("Seven dots around a circle, numbered 0 to 6. The arc through 0, 1, 2 is drawn thick close outside the "
       "circle. Further out, four more arcs of three places are drawn, each meeting the first arc: two solid arcs "
       "starting at 1 and at 2, and two dashed arcs ending at 1 and at 0. Each solid arc is disjoint from one "
       "dashed arc.")


def ang(p):
    return math.pi / 2 - 2 * math.pi * p / N


def arc(c, start, r, **kw):
    a0, a1 = ang(start) + 0.25, ang(start + K - 1) - 0.25
    c.arc((0, 0), r, math.degrees(a1), math.degrees(a0), **kw)


@figure("d11-dbc-katona", size=(FULL, 2.6), alt=ALT)
def katona(c):
    c.circle((0, 0), 1.0, color=tint("ink", 0.6), width=0.5)
    for p in range(N):
        x, y = math.cos(ang(p)), math.sin(ang(p))
        c.point((x, y), r=2.0)
        c.label((0.82 * x, 0.82 * y), str(p), pos="center", size="scriptsize")
    arc(c, 0, 1.12, color="ink", width=2.2)
    arc(c, 1, 1.26, color="series2", width=1.2)
    arc(c, 2, 1.4, color="series1", width=1.2)
    arc(c, (1 - K + 1) % N, 1.54, color="series1", width=1.2, dash="dashed")
    arc(c, (0 - K + 1) % N, 1.68, color="series2", width=1.2, dash="dashed")
    c.label((2.0, 0.7), r"A = \{0, 1, 2\} \text{ (thick)}", pos="right", size="footnotesize")
    c.label((2.0, 0.25), r"\{1, 2, 3\} \text{ and } \{5, 6, 0\} \text{ are disjoint (orange)}", pos="right",
            size="footnotesize")
    c.label((2.0, -0.2), r"\{2, 3, 4\} \text{ and } \{6, 0, 1\} \text{ are disjoint (blue)}", pos="right",
            size="footnotesize")
    c.label((2.0, -0.65), r"\text{so at most } 1 + 2 = 3 \text{ arcs}", pos="right", size="footnotesize")
