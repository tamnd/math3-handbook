"""S7, Chapter 4, fig:symm-opening. Kim's paint butterfly: (a) a sheet folded down the middle and opened, with a
blob of wet paint on the right half; (b) after she folds, presses and opens the sheet, the paint has printed a
mirror image of the blob on the left half, and the two halves make a butterfly.

Method: the left wing is the reflection of the right wing in the fold line x = 7 (reflect() of the helper); an assert
checks that each point of the print is as far from the fold as its partner.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import SHADE, kid, mirror, rect, reflect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CORNERS = [(0.0, 2.2), (0.35, 2.6), (0.95, 2.75), (1.6, 2.55), (1.55, 1.95), (0.95, 1.6), (1.4, 1.15), (1.3, 0.5),
           (0.75, 0.3), (0.25, 0.55), (0.0, 0.9)]


def smooth(ps, rounds=4):
    """Cut the corners of an open path (Chaikin), keeping its two ends."""
    for _ in range(rounds):
        out = [ps[0]]
        for p, q in zip(ps, ps[1:]):
            out += [(0.75 * p[0] + 0.25 * q[0], 0.75 * p[1] + 0.25 * q[1]),
                    (0.25 * p[0] + 0.75 * q[0], 0.25 * p[1] + 0.75 * q[1])]
        ps = out + [ps[-1]]
    return ps


WING = smooth(CORNERS)                          # starts and ends on the fold x = 0
assert WING[0][0] == 0 and WING[-1][0] == 0
F1, F2 = 2.0, 7.0                               # the fold lines of the two sheets
RIGHT = [(F2 + x, y) for x, y in WING]
LEFT = [reflect(p, (F2, 0), (F2, 3)) for p in RIGHT]
for p, q in zip(RIGHT, LEFT):
    assert abs((p[0] - F2) + (q[0] - F2)) < 1e-9 and abs(p[1] - q[1]) < 1e-9


@figure("s7-symm-opening", size=(FULL, 1.75), alt="Two sheets of paper. On the first, a blob of paint sits on the right of the fold line. On the second, after folding and pressing, the blob has printed on the left too, and the two halves make a butterfly.")
def symm_opening(c):
    kid(c, "normalsize")
    rect(c, 0, 0, 4, 3, fill="white")
    mirror(c, (F1, -0.2), (F1, 3.2))
    c.polygon([(F1 + x, y) for x, y in WING], fill=SHADE, color=SHADE, width=0.1)
    c.path([(F1 + x, y) for x, y in WING], color="ink", width=0.6)
    c.text((2.0, -0.5), "(a) paint on one half", size="normalsize")
    c.arrow((4.35, 1.5), (4.65, 1.5), width=1.0)
    rect(c, 5, 0, 9, 3, fill="white")
    mirror(c, (F2, -0.2), (F2, 3.2))
    for wing in (RIGHT, LEFT):
        c.polygon(wing, fill=SHADE, color=SHADE, width=0.1)
        c.path(wing, color="ink", width=0.6)
    c.path([(F2, 0.6), (F2 + 0.1, 1.55), (F2, 2.6), (F2 - 0.1, 1.55)], closed=True, smooth=True, fill="ink",
           color="ink", width=0.5)
    c.text((7.0, -0.5), "(b) fold, press and open", size="normalsize")
    c.path([(F2 - 0.05, 2.55), (F2 - 0.35, 2.92)], color="ink", width=0.7)
    c.path([(F2 + 0.05, 2.55), (F2 + 0.35, 2.92)], color="ink", width=0.7)
