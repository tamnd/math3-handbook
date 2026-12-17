"""N4, Chapter 12, fig:pbt-proof. The proof of the Poincare-Bendixson theorem for the van der Pol system with
mu = 0.3, and the transversal on the positive x axis.

The cycle is the fixed point of the return map (pbtkit.cycle); the program checks that it crosses at 2.0009 to four
places. (a) From (0.1, 0) the crossings increase: 0.257, 0.634, 1.292, 1.811, 1.968. (b) From (4, 0) they decrease:
2.082, 2.012, 2.003. The program checks the order and that the last crossing is within 0.04 of the cycle point.
"""

import numpy as np
from n4kit import draw_orbit, frame
from pbtkit import crossings, cycle, vdp

from mhb.figlib import WIDE, figure, style

F = vdp(0.3)
S, T, CYC = cycle(F, (0, 0), (1, 0), 1.5, 2.5, 0.004)
assert abs(S - 2.0009) < 1e-4, S
QA, A = crossings(F, (0, 0), (1, 0), 0.1, 0.004, 5)
QB, B = crossings(F, (0, 0), (1, 0), 4.0, 0.004, 3)
assert all(x < y for x, y in zip(QA, QA[1:])) and all(x > y for x, y in zip(QB, QB[1:]))
assert abs(QA[-1] - S) < 0.04 and abs(QB[-1] - S) < 0.04
assert np.allclose(QA[1:], (0.257, 0.634, 1.292, 1.811, 1.968), atol=1e-3), QA

ALT = ("Two panels with the same accent closed loop around the origin and an accent segment on the positive "
       "horizontal axis. Left: a grey orbit spirals out from near the origin, and dots on the segment mark its "
       "crossings, which move outwards towards the loop. Right: a grey orbit comes in from far right, and its "
       "crossings move inwards towards the loop.")


@figure("n4-pbt-proof", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def proof(a, b):
    for c, Q, P, title, top in ((a, QA, A, "from inside", 2.4), (b, QB, B, "from outside", 4.3)):
        box = (-top, top, -top, top)
        frame(c, *box)
        c.caption = title
        draw_orbit(c, P[::4], box, at=0.3, color="muted")
        c.path([tuple(map(float, p)) for p in CYC[::6]], color="accent", width=style.CURVE, closed=True)
        c.segment((0.05, 0), (top - 0.1, 0), color="accent", width=style.VECTOR)
        for q in Q:
            c.point((q, 0), color="ink", r=1.6)
        c.label((top - 0.1, 0), "L", pos="above left", color="accent", size="footnotesize")
