"""D5, Chapter 4, fig:cbd-greedy. The greedy choice of codewords outside the balls of radius d - 1.

A schematic picture in the plane. The points c1, ..., c5 are chosen one after the other, each at distance more than
d - 1 from the earlier ones, and each gets a disc of radius d - 1. The discs overlap. The program checks that no
center lies in the disc of another one, that the hollow point x is outside all discs, and that some discs overlap.
"""

from math import dist

from mhb.figlib import FULL, figure, tint

R = 1.55
CENTERS = [(1.6, 1.3), (3.55, 1.75), (3.0, -0.35), (5.2, 0.15), (1.0, -0.75)]
X = (8.0, 2.2)
assert all(dist(p, q) > R for i, p in enumerate(CENTERS) for q in CENTERS[:i])
assert all(dist(X, p) > R for p in CENTERS)
assert sum(dist(p, q) < 2 * R for i, p in enumerate(CENTERS) for q in CENTERS[:i]) >= 4

ALT = ("A gray rectangle for all words. Five tinted discs of equal radius d minus 1 have the centers c1 to c5, in the "
       "order of the choice. The discs overlap, but no center lies in the disc of another one. A hollow point x lies "
       "outside all five discs and is marked as the next choice.")


@figure("d5-cbd-greedy", size=(FULL, 2.3), alt=ALT)
def greedy(c):
    c.region([(-0.9, -2.6), (9.6, -2.6), (9.6, 3.6), (-0.9, 3.6)], color="muted", k=0.85)
    for p in CENTERS:
        c.circle(p, R, color=tint("accent", 0.8), width=0.1, fill=tint("accent", 0.8))
    for p in CENTERS:
        c.circle(p, R, color="accent", width=0.7)
    for i, p in enumerate(CENTERS):
        c.point(p, f"c_{i + 1}", pos="above", color="ink", size="footnotesize")
    p = CENTERS[3]
    c.segment(p, (p[0], p[1] - R), color="ink", width=0.6)
    c.label((p[0], p[1] - 0.8), "d - 1", pos="right", size="footnotesize")
    c.point(X, "x", pos="above", hollow=True, size="footnotesize")
    c.text((X[0], X[1] - 0.15), "a possible next word", pos="below", size="footnotesize")
