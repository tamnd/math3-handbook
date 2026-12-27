"""P5, Chapter 10, fig:gchn-band. The bits in a second for the width W of a band, with P/N_0 = 1.

C_W = W log(1 + 1/W) is increasing and has the limit log e = 1.443. The program checks both on the drawn points.
"""

import math

from mhb.figlib import WIDE, figure


def bits(w):
    return w * math.log2(1 + 1 / w) if w else 0.0


LIMIT = math.log2(math.e)
PTS = [(8 * (i / 200) ** 2, bits(8 * (i / 200) ** 2)) for i in range(201)]
assert all(p[1] < q[1] < LIMIT for p, q in zip(PTS, PTS[1:]))
assert abs(LIMIT - 1.443) < 5e-4 and bits(1) == 1 and abs(bits(8) - 1.3594) < 1e-4

ALT = ("A graph with W from 0 to 8 on the horizontal axis and the bits in a second from 0 to 1.443 on the vertical one. "
       "The curve starts at 0, rises steeply, passes the height 1 at W = 1 and then bends to the right. At W = 8 it has "
       "the height 1.36. A dashed horizontal line at the height 1.443 stays above it.")


@figure("p5-gchn-band", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def band(c):
    c.axes(0, 2, 0, 1.55, xlabel="W", ylabel="C_W", xticks=[0.25, 0.5, 1, 1.5, 2], yticks=[0.5, 1, LIMIT],
           xticklabels=["1", "2", "4", "6", "8"],
           yticklabels=["0.5", "1", "1.443"], over=0.08)
    c.segment((0, LIMIT), (2, LIMIT), color="ink", width=0.9, dash="dashed")
    c.curve([(w / 4, y) for w, y in PTS], color="accent", width=1.3)
