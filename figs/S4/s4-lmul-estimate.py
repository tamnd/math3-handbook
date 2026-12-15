"""S4, Chapter 5, fig:s4-lmul-estimate. A number line from 0 to 1600. The products 40 x 20 = 800 and 50 x 30 = 1500
mark the ends of a tinted band; the answer 1150 of 46 x 25 is in the band (accent), and Ben's 322 is far outside it
(an open dot).

Method: the ends come from the tens below and above 46 and 25; the program checks that 1150 is between them and that
322 is not.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import LIGHT, check  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

LO, HI, ANS, BEN = 40 * 20, 50 * 30, 46 * 25, 322
check("answer", ANS, 1150)
assert LO < ANS < HI and not LO < BEN < HI
S = 0.0032


@figure("s4-lmul-estimate", size=(FULL, 1.5), alt="A number line from 0 to 1600. A band runs from 800, which is 40 times 20, to 1500, which is 50 times 30. The answer 1150 is inside the band. Ben's answer 322 is far to the left of it.")
def estimate(c):
    kid(c)
    c.polygon([(LO * S, -0.12), (HI * S, -0.12), (HI * S, 0.12), (LO * S, 0.12)], color=None, fill=LIGHT)
    c.segment((0, 0), (1600 * S, 0), color="ink", width=0.8)
    for v in range(0, 1601, 100):
        big = v % 400 == 0
        c.segment((v * S, -0.1 if big else -0.06), (v * S, 0.1 if big else 0.06), color="ink", width=0.5)
        if big:
            c.label((v * S, -0.35), str(v), pos="center", size="normalsize")
    for v, t in ((LO, r"40 \times 20"), (HI, r"50 \times 30")):
        c.label((v * S, 0.5), t, pos="center", size="normalsize")
    c.circle((ANS * S, 0), 0.08, color="ink", width=0.6, fill="accent")
    c.label((ANS * S, 0.5), str(ANS), pos="center", color="accent")
    c.circle((BEN * S, 0), 0.08, color="ink", width=0.8, fill="white")
    c.label((BEN * S, 0.5), str(BEN), pos="center")
