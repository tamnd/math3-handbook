"""D1, Chapter 12, fig:gale-shapley-rounds. The algorithm of Gale and Shapley in three rounds.

Proposers A, B, C on the left and receivers 1, 2, 3 on the right, with the lists of gsprefs.py written beside them.
In each panel the proposals of the round are arrows: a solid accent arrow when the receiver holds the proposal at the
end of the round, a dashed grey arrow when it rejects it. Pairs held from earlier rounds are thin accent lines.
Round 1: A and B propose to 1, which holds B; C proposes to 2. Round 2: A proposes to 2, which drops C for A.
Round 3: C proposes to 3. The method: the program runs the rounds and checks that the result A2, B1, C3 is stable.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gsprefs import POS, PROP, RECV, RUN  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib import style  # noqa: E402

ALT = ("Three panels, rounds 1 to 3. In each, A, B and C stand on the left with their lists, and 1, 2 and 3 on the "
       "right with theirs. Round 1: arrows from A and B to 1 and from C to 2; the arrow from A is dashed. Round 2: "
       "an arrow from A to 2; the old pair C2 is gone. Round 3: an arrow from C to 3. The final pairs are A2, B1, C3.")


def shrink(p, q, t=0.1):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1]))


@figure("d1-gale-shapley-rounds", size=(FULL, 1.6), panels=3, alt=ALT)
def gs_rounds(*cvs):
    for k, (cv, (props, held)) in enumerate(zip(cvs, RUN)):
        new = {(p, r) for p, r, _ in props}
        for r, p in held.items():
            if (p, r) not in new:
                cv.segment(POS[p], POS[r], color="accent", width=style.VECTOR)
        for p, r, ok in props:
            a, b = shrink(POS[p], POS[r])
            if ok:
                cv.arrow(a, b, color="accent", width=style.CURVE)
            else:
                cv.arrow(a, b, color="muted", dash="dashed")
        for p in PROP:
            cv.point(POS[p])
            cv.label(POS[p], p + r"\colon " + r"\,".join(PROP[p]), pos="left", size="footnotesize")
        for r in RECV:
            cv.point(POS[r])
            cv.label(POS[r], r + r"\colon " + r"\,".join(RECV[r]), pos="right", size="footnotesize")
        cv.caption = f"round {k + 1}"
