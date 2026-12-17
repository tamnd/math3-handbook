"""G2, Chapter 4, fig:wpg-friezes. The seven frieze groups, each drawn as the orbit of one flag.

Each row is built by wpgkit from the generators of a frieze group, with the translation by (1, 0). The program
checks the order of the point group of each group, whether it has a horizontal mirror, a vertical mirror and a glide
axis that is not a mirror, and that the seven rows give seven different answers.
"""

import numpy as np

from mhb.figlib import FULL, figure
from wpgkit import FLAG, FRIEZE, draw_copies, frieze, rot

NAMES = list(FRIEZE)
BAND = 0.8
GROUPS = {n: frieze(n) for n in NAMES}
PLACES = {n: GROUPS[n].best_point(band=BAND) for n in NAMES}
RADIUS = 0.42 * min(d for _, d in PLACES.values())    # so no two copies meet in any row


def facts(g):
    mirrors, glides = g.axes()
    horiz = any(abs(d[1]) < 1e-9 for _, d in mirrors)
    vert = any(abs(d[0]) < 1e-9 for _, d in mirrors)
    return len(g.reps), horiz, vert, bool(glides) and not horiz


FACTS = {n: facts(GROUPS[n]) for n in NAMES}
assert FACTS["hop"] == (1, False, False, False) and FACTS["step"] == (2, False, False, True)
assert FACTS["jump"] == (2, True, False, False) and FACTS["spinning jump"] == (4, True, True, False)
assert FACTS["spinning sidle"] == (4, False, True, True)
assert len(set(FACTS.values())) == 7

ALT = ("Seven horizontal strips of flags, one under the other, each labelled on the left with a name and on the right "
       "with two symbols. From top to bottom: hop, step, sidle, spinning hop, spinning sidle, jump and spinning jump. "
       "Grey flags are mirror images of the coloured ones.")


@figure("g2-wpg-friezes", size=(FULL, 3.4), alt=ALT)
def friezes(c):
    for i, n in enumerate(NAMES):
        y = -1.0 * i
        g = GROUPS[n]
        p, _ = PLACES[n]
        motif = FLAG @ rot(20).T * RADIUS + p + np.array([0.0, y])
        copies = [(pts, det) for pts, det in g.copies(motif - [0, y], (0, 6, -1, 1), n=8)
                  if -0.05 <= pts.mean(axis=0)[0] <= 6.05]
        draw_copies(c, [(pts + [0, y], det) for pts, det in copies])
        c.segment((-0.15, y), (6.15, y), color="muted", width=0.4)
        c.text((-0.3, y), n, pos="left")
        _, intl, orb = FRIEZE[n]
        c.label((6.3, y), r"\mathrm{" + intl + r"}\quad " + orb, pos="right")
