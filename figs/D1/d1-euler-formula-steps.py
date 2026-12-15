"""D1, Chapter 13, fig:euler-formula-steps. The two steps of the proof of Euler's formula.

(a) A connected plane graph with a cycle; the dashed edge lies on a cycle, so the faces on its two sides differ.
(b) The drawing without that edge: the two faces have become one, and v - e + f is the same. (c) A tree: it has
one face, and removing the leaf at the dashed edge keeps v - e + f. The method: the program traces the faces of each
drawing from its rotation system and checks the counts written under the panels, and that the two sides of the
dashed edge in (a) are two different faces.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import faces, outer_face  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POS = {0: (0, 0), 1: (1.6, 0), 2: (1.6, 1.4), 3: (0, 1.4), 4: (0.8, 2.3), 5: (2.4, 0.7)}
EDGES = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 3), (1, 5), (0, 2)]
CUT = (0, 2)
REST = [e for e in EDGES if e != CUT]
F_A, F_B = faces(POS, EDGES), faces(POS, REST)


def face_of(fs, u, v):
    """The face whose walk uses the step u -> v."""
    return next(i for i, f in enumerate(fs) if any((f[k], f[(k + 1) % len(f)]) == (u, v) for k in range(len(f))))


assert face_of(F_A, 0, 2) != face_of(F_A, 2, 0)
assert len(F_B) == len(F_A) - 1
VEF_A = (len(POS), len(EDGES), len(F_A))
VEF_B = (len(POS), len(REST), len(F_B))
assert VEF_A == (6, 8, 4) and VEF_B == (6, 7, 3)

TPOS = {0: (0, 0.3), 1: (0.9, 0.9), 2: (1.9, 0.6), 3: (0.6, 1.9), 4: (2.4, 1.7), 5: (1.8, 2.3)}
TEDGES = [(0, 1), (1, 2), (1, 3), (2, 4), (4, 5)]
LEAF = (4, 5)
F_T = faces(TPOS, TEDGES)
assert len(F_T) == 1 and len(TPOS) - len(TEDGES) + len(F_T) == 2
F_T2 = faces({v: p for v, p in TPOS.items() if v != 5}, [e for e in TEDGES if e != LEAF])
assert len(F_T2) == 1
OUT_A = outer_face(POS, F_A)

ALT = ("Three panels. (a) A plane graph with 6 vertices and 8 edges: a square, a roof triangle, a diagonal of the "
       "square drawn dashed, and a pendant edge; the two triangles on the sides of the dashed diagonal are shaded "
       "differently. (b) The same drawing without the diagonal: the square is now one face. (c) A tree with 6 "
       "vertices whose leaf edge at the top right is dashed.")


@figure("d1-euler-formula-steps", size=(FULL, 1.75), panels=3, alt=ALT)
def euler_steps(a, b, c):
    a.region([POS[v] for v in (0, 1, 2)], k=0.86)
    a.region([POS[v] for v in (0, 2, 3)], k=0.7)
    for e in REST:
        a.segment(POS[e[0]], POS[e[1]], width=0.9)
    a.segment(POS[0], POS[2], color="accent", width=1.4, dash="dashed")
    a.caption = r"$%d - %d + %d = 2$" % VEF_A
    b.region([POS[v] for v in (0, 1, 2, 3)], k=0.8)
    for e in REST:
        b.segment(POS[e[0]], POS[e[1]], width=0.9)
    b.caption = r"$%d - %d + %d = 2$" % VEF_B
    for e in TEDGES:
        if e != LEAF:
            c.segment(TPOS[e[0]], TPOS[e[1]], width=0.9)
    c.segment(TPOS[4], TPOS[5], color="accent", width=1.4, dash="dashed")
    c.caption = r"$6 - 5 + 1 = 2$, then $5 - 4 + 1 = 2$"
    for cv, pos in ((a, POS), (b, POS), (c, TPOS)):
        for v, p in pos.items():
            cv.point(p, r=1.8)
