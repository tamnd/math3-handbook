"""N1, Chapter 15, fig:ps-abel. Two sums of power series as x tends to 1 from the left.

(a) L(x) = ln(1 + x) on [0, 1] (black) tends to ln 2 (dashed). To the right of x = 1, at the places 1 + k/10,
the points show the partial sums s_1, ..., s_8 of 1 - 1/2 + 1/3 - ...; they jump above and below ln 2 and close
in on it. (b) 1/(1 + x) on [0, 1] tends to 1/2 (dashed), but the partial sums of 1 - 1 + 1 - ... (points) are 1,
0, 1, 0, ... and have no limit. The function ln comes from Chapter 16 and is used only to draw. The method: the
program computes the partial sums as fractions and checks the alternating bound |s_k - ln 2| <= 1/(k + 1).
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

K = 8
S, t = [], Fraction(0)
for k in range(1, K + 1):
    t += Fraction((-1) ** (k + 1), k)
    S.append(t)
assert all(abs(float(S[k - 1]) - math.log(2)) <= 1 / (k + 1) for k in range(1, K + 1))
G = [1 if k % 2 == 1 else 0 for k in range(1, K + 1)]

ALT = ("Two panels. On the left, a black curve rises from 0 at x = 0 to ln 2 at x = 1, and to its right eight "
       "points jump above and below the dashed level ln 2 and come closer to it. On the right, a black curve falls "
       "from 1 at x = 0 to 1/2 at x = 1, and to its right eight points alternate between 1 and 0 around the dashed "
       "level 1/2.")


def side(c, f, level, pts, lab, ticks, ticklabels):
    c.axes(0, 1.9, 0, 1.1, xticks=[0.5, 1], yticks=ticks, yticklabels=ticklabels)
    c.segment((0, level), (1.9, level), color="muted", width=style.CTRL, dash="dashed")
    c.segment((1, 0), (1, 1.1), color="muted", width=style.CONSTR)
    c.function(f, 0, 1, color="ink", width=style.CURVE)
    for k, v in enumerate(pts, 1):
        c.point((1 + k / 10, float(v)), r=1.6, color="series1")
    c.label((1.1, float(pts[0])), lab, pos="above", color="series1", size="footnotesize", gap=3)


@figure("n1-abel-limit", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def abel(a, b):
    side(a, lambda x: math.log(1 + x), math.log(2), S, "s_1", [0.5, math.log(2), 1], ["0.5", "\\ln 2", "1"])
    a.caption = "$1 - \\frac12 + \\frac13 - \\cdots$"
    side(b, lambda x: 1 / (1 + x), 0.5, G, "s_1", [0.5, 1], ["\\frac12", "1"])
    b.caption = "$1 - 1 + 1 - \\cdots$"
