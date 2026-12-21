"""S6, Chapter 1, fig:tenth-opening. Ben and Lan jump along a metre tape from 0 to 2 m. The tape has a long tick at
each metre and a short tick at each tenth of a metre. Ben's jump ends on the tick 1.3; Lan's jump ends halfway between
the ticks 1.2 and 1.3, where the tape has no tick.

Method: the tape is dnumline from 0 to 2 with step 0.1 and labels at the whole metres only. Ben's end is 13/10 and
Lan's end is 125/100; the assert checks that Lan's end is not on a tenth.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BEN, LAN = F(13, 10), F(125, 100)
assert (BEN * 10).denominator == 1 and (LAN * 10).denominator != 1


@figure("s6-tenth-opening", size=(WIDE, 1.9), alt="A tape from 0 to 2 metres marked in tenths. Ben's jump ends on the mark 1.3. Lan's jump ends between the marks 1.2 and 1.3.")
def opening(c):
    kid(c)
    n0 = len(c.items)
    X = dnumline(c, 0, 2, "0.1", unit=4.0, label_every=10)
    tape_labels = [it for it in c.items[n0:] if it["kind"] == "label"]
    hop(c, X(0), X(BEN), height=0.9, label="\\text{Ben}")
    hop(c, X(0), X(LAN), height=0.45, label="\\text{Lan}", below=True, color="ink")
    dot(c, X(BEN), 0.0)
    dot(c, X(LAN), 0.0, hollow=True)
    c.text((X(2) + 0.45, 0.0), "m", pos="right")
    for it in tape_labels:  # Lan's jump passes over the metre number 1: draw the numbers last, with a halo
        c.items.remove(it)
        it["halo"] = True
        c.items.append(it)
