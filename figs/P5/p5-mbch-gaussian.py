"""P5, Chapter 12, fig:mbch-gaussian. The region of two senders with normal noise, and the pairs from turns.

P1 = P2 = 10 and N = 1. The program checks the corners and that the curve touches the upper side at the share 1/2.
"""

import math

from mhb.figlib import WIDE, figure, tint


def cap(s):
    return 0.5 * math.log2(1 + s)


P = 10
A, C = cap(P), cap(2 * P)
assert (round(A, 3), round(C, 3), round(C - A, 3)) == (1.730, 2.196, 0.466)
SHARES = [k / 200 for k in range(1, 200)]
TURNS = [(0.0, A)] + [(t * cap(P / t), (1 - t) * cap(P / (1 - t))) for t in SHARES] + [(A, 0.0)]
SUMS = [x + y for x, y in TURNS]
assert SUMS.index(max(SUMS)) == 100 and abs(max(SUMS) - C) < 1e-12

ALT = ("Axes with the rates of the two senders. A shaded pentagon has the marked corners (1.73, 0.47) and (0.47, 1.73). "
       "A curve bends from (0, 1.73) to (1.73, 0) and touches the sloping upper side of the pentagon at one marked "
       "point in its middle, (1.1, 1.1). A straight dashed line joins the same two ends below the curve.")


@figure("p5-mbch-gaussian", size=(WIDE, 3.0), alt=ALT)
def gaussian(c):
    c.polygon([(0, 0), (A, 0), (A, C - A), (C - A, A), (0, A)], fill=tint("accent", 0.85), color="accent", width=1.2)
    c.curve(TURNS, color="ink", width=1.0)
    c.segment((A, 0), (0, A), color="ink", width=0.9, dash="dashed")
    c.axes(0, 2, 0, 2, xlabel="R_1", ylabel="R_2", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1, 1.5, 2], over=0.18, zero="")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.point((A, C - A), "(1.73, 0.47)", pos="right", color="accent", lcolor="ink", size="footnotesize")
    c.point((C - A, A), "(0.47, 1.73)", pos="above right", color="accent", lcolor="ink", size="footnotesize")
    c.point((C / 2, C / 2), r"\lambda = \tfrac12", pos="above right", size="footnotesize")
