"""D11, Chapter 1, fig:atk-chord-add. A new chord that crosses k chords is cut into k + 1 pieces.

Four chords are drawn in grey; the new chord, in the accent, crosses three of them at the marked points, so it is
cut into four pieces, numbered along the chord, and each piece cuts one old region in two. The method: the program
computes the crossing points of the new chord with the old ones, checks that there are 3 of them and that no two
coincide, and that the regions go from 1 + 4 + 4 = 9 to 1 + 5 + 7 = 13, an increase of 4.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import chord_cross, on_circle  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P = dict(zip("ABCDEFGHIJ", on_circle([100, 150, 200, 230, 280, 320, 10, 50, 125, 260])))
OLD = [("A", "E"), ("B", "G"), ("C", "H"), ("D", "F")]
NEW = ("I", "J")


def crossings(segs):
    return [x for i in range(len(segs)) for j in range(i + 1, len(segs))
            if (x := chord_cross(*(P[v] for v in segs[i]), *(P[v] for v in segs[j]))) is not None]


def regions_of(segs):
    """1 + chords + inner points, valid since no three chords meet in one point (checked below)."""
    return 1 + len(segs) + len(crossings(segs))


CUTS = [x for s in OLD if (x := chord_cross(P[NEW[0]], P[NEW[1]], P[s[0]], P[s[1]])) is not None]
assert len(CUTS) == 3
allx = crossings(OLD + [NEW])
assert all(math.dist(allx[i], allx[j]) > 1e-6 for i in range(len(allx)) for j in range(i + 1, len(allx)))
assert regions_of(OLD) == 9 and regions_of(OLD + [NEW]) == 13
CUTS.sort(key=lambda x: math.dist(x, P[NEW[0]]))
STOPS = [P[NEW[0]]] + CUTS + [P[NEW[1]]]

ALT = ("A circle with four grey chords that cut it into 9 regions. A new chord in the accent colour runs from the "
       "upper left to the bottom of the circle and crosses three of the grey chords at marked points. Its four "
       "pieces are numbered 1 to 4, and the circle now has 13 regions.")


@figure("d11-atk-chord-add", size=(FULL, 2.2), alt=ALT)
def chord_add(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    for a, b in OLD:
        c.segment(P[a], P[b], color="muted", width=0.6)
    c.segment(P[NEW[0]], P[NEW[1]], color="accent", width=1.2)
    for v in "ABCDEFGH":
        c.point(P[v], r=1.6)
    for v in NEW:
        c.point(P[v], r=2.0, color="accent")
    for x in CUTS:
        c.point(x, r=2.0, color="accent")
    for k in range(4):
        m = ((STOPS[k][0] + STOPS[k + 1][0]) / 2, (STOPS[k][1] + STOPS[k + 1][1]) / 2)
        c.label(m, str(k + 1), pos="left", color="accent", size="footnotesize")
