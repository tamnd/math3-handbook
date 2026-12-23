"""N16, Chapter 9, fig:orn-opening. The laws (1/4, 1/4, 1/4, 1/4) and (1/2, 1/8, 1/8, 1/8, 1/8) as bars.

A bar has the width p(a) and the height -log2 p(a), so its area is the share of the symbol a in the entropy. The program
asserts that the widths have the sum 1 and that the areas have the sum 2 on both sides.
"""

import math

from mhb.figlib import FULL, figure, tint

LAWS = ((0.25,) * 4, (0.5,) + (0.125,) * 4)
for law in LAWS:
    assert abs(sum(law) - 1) < 1e-12
    assert abs(sum(-a * math.log2(a) for a in law) - 2) < 1e-12

ALT = ("Two panels with bars on the interval from 0 to 1. Left: four bars of width one quarter and height 2. Right: one "
       "bar of width one half and height 1, and four bars of width one eighth and height 3.")


@figure("n16-orn-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    for c, law, names in ((left, LAWS[0], [r"\tfrac14"] * 4), (right, LAWS[1], [r"\tfrac12"] + [r"\tfrac18"] * 4)):
        c.axes(0, 1.06, 0, 3.3, xlabel="", ylabel=r"-\log_2 p(a)", xticks=[], yticks=[1, 2, 3], zero="", over=0.0)
        x = 0.0
        for k, (a, name) in enumerate(zip(law, names)):
            h = -math.log2(a)
            c.polygon([(x, 0), (x + a, 0), (x + a, h), (x, h)], fill=tint("accent", 0.88 if k % 2 else 0.76),
                      color="ink", width=0.6)
            c.label((x + a / 2, 0), name, pos="below", size="footnotesize", gap=3)
            x += a
