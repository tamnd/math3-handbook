"""D1, Chapter 12, fig:stable-blocking. A blocking pair of a matching that is not stable.

The proposers and receivers of gsprefs.py with the matching A1, B3, C2 in ink. The pair B and 1 is dashed in the
accent colour: B prefers 1 to its partner 3, and 1 prefers B to its partner A. The method: the program lists all
blocking pairs of the matching and checks that (B, 1) is the only one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gsprefs import POS, PROP, RECV, blocking  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib import style  # noqa: E402

M = {"A": "1", "B": "3", "C": "2"}
assert blocking(M) == [("B", "1")]

ALT = ("Three dots A, B, C on the left with their lists and three dots 1, 2, 3 on the right with theirs. Solid lines "
       "join A to 1, B to 3 and C to 2. A dashed coloured line joins B to 1.")


@figure("d1-stable-blocking", size=(WIDE * 0.55, 1.6), alt=ALT)
def stable_blocking(c):
    for p, r in M.items():
        c.segment(POS[p], POS[r], color="ink", width=style.VECTOR)
    c.segment(POS["B"], POS["1"], color="accent", width=style.CURVE, dash="dashed")
    for p in PROP:
        c.point(POS[p])
        c.label(POS[p], p + r"\colon " + r"\,".join(PROP[p]), pos="left", size="footnotesize")
    for r in RECV:
        c.point(POS[r])
        c.label(POS[r], r + r"\colon " + r"\,".join(RECV[r]), pos="right", size="footnotesize")
