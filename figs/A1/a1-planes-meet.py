"""A1, Chapter 2, fig:planes-meet. Three planes in space and their meeting set.

(a) x + y + z = 6, 2x + y - z = 1, x - y + 2z = 5 meet in the one point (1, 2, 3). (b) z = 3, x = 1 and x + z = 4
all contain the line x = 1, z = 3. (c) With x + z = 5 in place of x + z = 4, each pair of planes meets in a line, the
three lines are parallel, and no point lies on all three. planes_meet finds the kind from the ranks, in fractions.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.linalg import planes_meet
from mhb.figlib.space import best_view

CASES = [
    ("one", "one point", [(1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)]),
    ("many", "one line", [(0, 0, 1, 3), (1, 0, 0, 1), (1, 0, 1, 4)]),
    ("none", "no point", [(0, 0, 1, 3), (1, 0, 0, 1), (1, 0, 1, 5)]),
]
EDGES = ("accent", "muted", "ink")              # the outline of each plane, as in fig:elimination-steps
# one view for the three panels, chosen so that no plane is seen edge on
VIEW = best_view([r[:3] for _, _, rows in CASES for r in rows])


ALT = ("Three boxes of three planes, one tinted. (a) The planes cross in lines that meet at one dot. (b) A level "
       "tinted plane, an upright plane and a slanted plane share one bold line. (c) The slanted plane is moved; the "
       "planes meet in pairs along three parallel lines.")


@figure("a1-planes-meet", size=(FULL, 2.0), panels=3, view=VIEW, alt=ALT)
def planes(*panels):
    for c, (kind, words, rows) in zip(panels, CASES, strict=True):
        assert planes_meet(c, rows, half=1.5, center=(1, 2, 3), edges=EDGES) == kind
        c.caption = words
