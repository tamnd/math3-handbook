"""P1, Chapter 7, fig:jd-independent-dependent. Independent and dependent pairs as scatter plots.

Panel (a): 300 independent uniform points (U, V) of the unit square. Panel (b): the same points sorted to
(min(U, V), max(U, V)), all above the diagonal. Both panels shade the strip 0.75 <= x <= 0.85: in (a) its points
spread over the whole height, in (b) they all lie above 0.75. The program checks both facts.
"""

import random

from mhb.figlib import FULL, figure, style, tint

rng = random.Random(11)
PTS = [(rng.random(), rng.random()) for _ in range(300)]
SORTED = [(min(p), max(p)) for p in PTS]
A, B = 0.75, 0.85
STRIP_A = [p for p in PTS if A <= p[0] <= B]
STRIP_B = [p for p in SORTED if A <= p[0] <= B]
assert min(y for _, y in STRIP_A) < 0.2 and max(y for _, y in STRIP_A) > 0.8
assert all(y >= A for _, y in STRIP_B)

ALT = ("Two unit squares with 300 dots each and a light vertical strip near x = 0.8. (a) The dots fill the square "
       "evenly, and the strip has dots at all heights. (b) All dots lie above the diagonal, and the dots in the strip "
       "are near the top.")


@figure("p1-independent-dependent", size=(FULL, 2.4), panels=2, alt=ALT)
def pairs(a, b):
    for c, pts, cap in ((a, PTS, r"$(U, V)$, independent"), (b, SORTED, r"$(\min, \max)$, dependent")):
        c.region([(A, 0), (B, 0), (B, 1), (A, 1)], color="accent", k=0.85)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.AXIS)
        for p in pts:
            c.point(p, r=0.75, color="accent" if A <= p[0] <= B else "ink")
        c.label((0, 0), "0", pos="below left", size="footnotesize")
        c.label((1, 0), "1", pos="below", size="footnotesize")
        c.label((0, 1), "1", pos="left", size="footnotesize")
        c.caption = cap
    b.segment((0, 0), (1, 1), color="muted", width=style.GRID, dash="dashed")
