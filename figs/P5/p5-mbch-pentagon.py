"""P5, Chapter 12, fig:mbch-pentagon. The pentagon of the adder for fair bits: the bounds 1, 1 and 1.5.

The program computes the bounds from the law of the sum and checks the two corners.
"""

import math

from mhb.figlib import WIDE, figure, tint

LAW = (0.25, 0.5, 0.25)
A = B = 1.0
C = -sum(p * math.log2(p) for p in LAW)
assert C == 1.5
CORNERS = [(A, C - A), (C - B, B)]
assert CORNERS == [(1, 0.5), (0.5, 1)]

ALT = ("Axes with the rates of the two senders. A shaded pentagon has the corners (0, 0), (1, 0), (1, 1/2), (1/2, 1) and "
       "(0, 1). The corners (1, 1/2) and (1/2, 1) have dots, and the side between them has the label R1 + R2 = 1.5. A "
       "dashed line inside the pentagon joins (1, 0) and (0, 1).")


@figure("p5-mbch-pentagon", size=(WIDE, 2.9), alt=ALT)
def pentagon(c):
    c.polygon([(0, 0), (A, 0), CORNERS[0], CORNERS[1], (0, B)], fill=tint("accent", 0.8), color="accent", width=1.2)
    c.segment((1, 0), (0, 1), color="ink", width=0.9, dash="dashed")
    c.axes(0, 1.1, 0, 1.1, xlabel="R_1", ylabel="R_2", xticks=[0.5, 1], yticks=[0.5, 1], over=0.1, zero="",
           xticklabels=[r"\frac12", "1"], yticklabels=[r"\frac12", "1"])
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.point(CORNERS[0], r"(1, \tfrac12)", pos="right", color="accent", lcolor="ink", size="footnotesize")
    c.point(CORNERS[1], r"(\tfrac12, 1)", pos="above", color="accent", lcolor="ink", size="footnotesize")
    c.label((0.76, 0.76), "R_1 + R_2 = 1.5", pos="above right", size="footnotesize")
