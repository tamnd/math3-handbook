"""S7, Chapter 1, fig:pla-fold-tester. How to make a right angle tester from a scrap of paper: (a) fold the scrap
once, and the fold is a straight edge; (b) fold again so that the straight edge lies on itself; (c) the corner at
the fold is a right angle; (d) open the paper: the two folds cross, and they make four right angles round the
point where they meet.

Method: the torn edge is the fixed list TORN of the helper. Panel (b) is the half of the scrap above the first fold,
panel (c) the quarter, and the asserts check that the corner of (c) is the meeting point of the folds.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import PAPER, TORN, kid, polar, tester  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)


def scrap(start, stop):
    return [polar(O, TORN[k % 36], 10 * k) for k in range(start, stop + 1)]


def frame(c):
    c.segment((-1.4, -1.35), (-1.4, -1.35), color="white", width=0.1)
    c.segment((1.4, 1.35), (1.4, 1.35), color="white", width=0.1)


@figure("s7-pla-fold-tester", size=(FULL, 1.5), panels=4, share=True, alt="Four steps. A torn scrap of paper with a dashed line across it. The scrap folded in half, with a straight edge at the bottom and a dashed line up the middle. The scrap folded again into a corner with a right angle mark. The scrap opened, with two folds that cross and four right angle marks.")
def pla_fold_tester(a, b, c, d):
    for k in (a, b, c, d):
        kid(k, "normalsize")
        frame(k)
    a.polygon(scrap(0, 35), fill=PAPER, width=0.7)
    a.segment((-1.3, 0), (1.3, 0), color="accent", width=1.0, dash="dashed")
    a.caption = "fold once"
    half = scrap(0, 18)
    assert abs(half[0][1]) < 1e-9 and abs(half[-1][1]) < 1e-9
    b.polygon(half, fill=PAPER, width=0.7)
    b.segment((-1.3, 0), (1.3, 0), color="ink", width=1.6)
    b.segment((0, 0), (0, 1.35), color="accent", width=1.0, dash="dashed")
    b.caption = "fold edge on edge"
    pts = tester(c, O, 1.0, 0.0)
    assert pts[0] == O and abs(pts[-1][0]) < 1e-9
    c.segment(O, (1.3, 0), color="ink", width=1.6)
    c.segment(O, (0, 1.3), color="ink", width=1.6)
    c.right_angle(O, (1, 0), (0, 1), s=7, color="accent")
    c.caption = "a right angle"
    d.polygon(scrap(0, 35), fill=PAPER, width=0.7)
    d.segment((-1.3, 0), (1.3, 0), color="ink", width=1.0, dash="dashed")
    d.segment((0, -1.3), (0, 1.3), color="ink", width=1.0, dash="dashed")
    for k in range(4):
        d.right_angle(O, polar(O, 1, 90 * k), polar(O, 1, 90 * k + 90), s=6, color="accent")
    d.caption = "open: four right angles"
