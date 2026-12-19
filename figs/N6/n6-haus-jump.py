"""N6, Chapter 13, fig:haus-jump. The bounds for the Cantor set jump at s = log 2/log 3.

The stage C_k of the Cantor set covers C by 2^k intervals of length 3^(-k), so H^s_delta(C) <= (2 * 3^(-s))^k for
delta = 3^(-k). The figure plots this bound against s in [0, 1] for k = 1, 2, 4, 8 and 16, clipped at height 3. The
value of k stands at the top end of each curve, and at the right end for k = 1. All curves pass through the point
(s_0, 1) with s_0 = log 2/log 3, about 0.6309. As k grows the bound tends to infinity for s < s_0 and to 0 for s >
s_0: the picture of thm:haus-jump.

The program checks that every curve takes the value 1 at s_0, and the values of the curve for k = 16 at s = 0.5
(more than 3) and s = 0.9 (less than 0.01).
"""

import math

from mhb.figlib import FULL, figure

S0 = math.log(2) / math.log(3)
KS = [1, 2, 4, 8, 16]
TOP = 3.0


def bound(k, s):
    return (2 * 3 ** -s) ** k


assert all(abs(bound(k, S0) - 1) < 1e-12 for k in KS)
assert bound(16, 0.5) > 3 and bound(16, 0.9) < 0.01

ALT = ("Five decreasing curves over s from 0 to 1, cut off at height 3. All pass through one point at s about "
       "0.63 and height 1, marked by a dot and a dashed vertical line. The steeper curves, for larger k, are "
       "above 3 to the left of that point and near 0 to the right.")


@figure("n6-haus-jump", size=(FULL, 2.0), aspect="auto", alt=ALT)
def jump(c):
    c.axes(0, 1, 0, TOP + 0.3, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06)
    c.segment((S0, 0), (S0, TOP), color="muted", width=0.5, dash="dashed")
    c.label((S0, 0), r"s_0", pos="below", size="footnotesize")
    for i, k in enumerate(KS):
        pts = [(j / 400, bound(k, j / 400)) for j in range(401)]
        pts = [p for p in pts if p[1] <= TOP]
        c.path(pts, color=f"series{i + 1}", width=0.9)
        if k == 1:
            c.label(pts[-1], "k = 1", pos="right", size="footnotesize")
        else:
            c.label(pts[0], str(k), pos="above", size="footnotesize")
    c.point((S0, 1))
    c.view(-0.08, 1.2, -0.3, 3.45)
