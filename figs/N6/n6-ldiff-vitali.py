"""N6, Chapter 10, fig:ldiff-vitali. The greedy choice of the Vitali covering lemma.

Twelve discs (centre x, centre y, radius) are given. The program sorts them by decreasing radius and keeps a disc
when it meets no disc kept so far, as in alg:ldiff-vitali. It checks that it keeps four discs, that these are
disjoint, and that every disc lies in the disc with the same centre as some kept disc and three times its radius.
"""

import math

from mhb.figlib import FULL, figure

DISCS = [
    (0.8, 1.0, 0.7), (2.4, 1.4, 0.6), (3.9, 0.8, 0.5), (2.2, 0.2, 0.35),
    (1.5, 1.6, 0.4), (0.2, 0.4, 0.3), (1.2, 0.2, 0.3), (3.1, 1.9, 0.35),
    (3.2, 0.9, 0.3), (4.3, 1.4, 0.3), (2.6, 0.45, 0.25), (0.5, 1.8, 0.3),
]


def meets(a, b):
    return math.dist(a[:2], b[:2]) < a[2] + b[2]


CHOSEN = []
for d in sorted(DISCS, key=lambda d: -d[2]):
    if not any(meets(d, c) for c in CHOSEN):
        CHOSEN.append(d)

assert len(CHOSEN) == 4
assert all(not meets(a, b) for a in CHOSEN for b in CHOSEN if a != b)
assert all(any(math.dist(d[:2], c[:2]) + d[2] <= 3 * c[2] for c in CHOSEN) for d in DISCS)

ALT = ("Twelve overlapping discs of different sizes in the plane, in grey. Four of them, the largest one and three "
       "others spread out, are drawn in accent and do not touch each other. Around each of these four a dashed "
       "circle with three times the radius is drawn, and these dashed circles cover all twelve discs.")


@figure("n6-ldiff-vitali", size=(FULL * 0.8, 2.6), aspect="equal", alt=ALT)
def vitali(c):
    for d in DISCS:
        if d not in CHOSEN:
            c.circle(d[:2], d[2], color="muted", width=0.6)
    for d in CHOSEN:
        c.region([(d[0] + d[2] * math.cos(t * math.pi / 72), d[1] + d[2] * math.sin(t * math.pi / 72))
                  for t in range(144)], color="accent")
        c.circle(d[:2], d[2], color="accent", width=1.1)
        c.circle(d[:2], 3 * d[2], color="accent", width=0.6, dash="dashed")
        c.point(d[:2], color="accent")
