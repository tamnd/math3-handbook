"""N2, Chapter 2, fig:top-compact-not.

Two continuous functions with no largest value. (a) The closed strip x >= 0, 0 <= y <= 1, not bounded, with the
values of x / (1 + x) at the points (k, 1/2), k = 1, ..., 4: 1/2, 2/3, 3/4, 4/5, which approach 1. (b) The open unit
disc, not closed, with the values of f(x, y) = x at points (0, 0), (0.5, 0), (0.8, 0), which approach 1 at the
missing boundary point (1, 0).

The method: the program checks that the labels are the values of the functions, that they increase, and that each
is less than 1, the supremum.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

VALS = [Fraction(k, k + 1) for k in range(1, 5)]
assert [str(v) for v in VALS] == ["1/2", "2/3", "3/4", "4/5"] and all(v < 1 for v in VALS)
assert VALS == sorted(VALS)
XS = [0.0, 0.5, 0.8]
assert all(x < 1 for x in XS) and XS == sorted(XS)
CIRCLE = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
L = 5.0
ALT = ("Two panels. The first shows a shaded horizontal strip between the lines y = 0 and y = 1, starting at the "
       "line x = 0 and running off to the right, where it fades out. Dots at x = 1, 2, 3 and 4 on the middle line "
       "carry the values 1/2, 2/3, 3/4 and 4/5. The second shows a shaded unit disc with a dashed edge. Dots at "
       "x = 0, 0.5 and 0.8 on the horizontal diameter carry the values 0, 0.5 and 0.8, and a hollow dot marks the "
       "edge point (1, 0).")


@figure("n2-compact-not", size=(FULL, 1.6), panels=2, ratios=(1.9, 1.0), share=True, alt=ALT)
def compact_not(a, b):
    a.view(-0.3, L + 0.3, -0.45, 1.45)
    a.region([(0, 0), (L, 0), (L, 1), (0, 1)])
    a.segment((0, 0), (L, 0), color="accent", width=1.2)
    a.segment((0, 1), (L, 1), color="accent", width=1.2)
    a.segment((0, 0), (0, 1), color="accent", width=1.2)
    a.segment((L, 0.5), (L + 0.3, 0.5), color="muted", width=0.6, dash="dotted")
    for k, v in enumerate(VALS, start=1):
        a.point((k, 0.5))
        a.label((k, 0.5), rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}", pos="above")
    a.label((0, 0), "0", pos="below", size="small")
    a.label((0, 1), "1", pos="left", size="small")
    b.view(-1.3, 1.3, -1.25, 1.25)
    b.region(CIRCLE)
    b.circle((0, 0), 1, color="accent", width=1.2, dash="dashed")
    for x, pos in zip(XS, ["above", "above", "below left"]):
        b.point((x, 0))
        b.label((x, 0), f"{x:g}", pos=pos, size="small")
    b.point((1, 0), color="accent", hollow=True)
    a.caption = r"$x / (1 + x)$ on a strip"
    b.caption = r"$x$ on the open disc"
