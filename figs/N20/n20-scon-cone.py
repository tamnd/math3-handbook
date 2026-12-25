"""N20, Chapter 12, fig:scon-cone. The cone |x| = |y| as the diagonal of a quarter plane, and the two circles over one point for k = 1.

The program checks that the point (1/sqrt 2, 1/sqrt 2) is on the unit circle and on the diagonal.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

S = 1 / math.sqrt(2)
assert abs(S * S + S * S - 1) < 1e-12
ALT = ("Two panels. (a) A quarter plane with the coordinates |x| and |y|. The cone is the diagonal, and it meets the quarter of the "
       "unit circle at a marked point. The region above the diagonal is shaded and has the letter E. (b) Two circles of the same "
       "radius 1 over the root of 2, one in the plane of x and one in the plane of y.")


@figure("n20-scon-cone", size=(FULL * 0.9, 2.2), panels=2, share=False, ratios=(1, 1.7), alt=ALT)
def draw(a, b):
    a.axes(0, 1.2, 0, 1.2, xlabel=r"|x|", ylabel=r"|y|", xticks=(1,), yticks=(1,), over=0.12)
    a.region([(0, 0), (1.2, 1.2), (0, 1.2)], color="accent", k=0.88)
    t = np.linspace(0, math.pi / 2, 61)
    a.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="muted", width=0.6, dash="dashed")
    a.segment((0, 0), (1.2, 1.2), color="accent", width=1.4)
    a.point((S, S))
    a.label((0.3, 0.72), "E", pos="center")
    a.caption = "the profile"
    for x, name in ((0, "x"), (2.1, "y")):
        b.circle((x, 0), S, color="accent", width=1.4)
        b.segment((x - 0.95, 0), (x + 0.95, 0), color="light", width=0.5)
        b.segment((x, -0.95), (x, 0.95), color="light", width=0.5)
        b.point((x, 0))
        b.segment((x, 0), (x + S * math.cos(0.7), S * math.sin(0.7)), color="ink", width=0.6)
        b.label((x + 0.5 * S * math.cos(0.7), 0.5 * S * math.sin(0.7)), r"\tfrac{1}{\sqrt2}", pos=130, gap=3)
        b.label((x + 0.8, 0.8), rf"{name} \in \mathbb{{R}}^2", pos="center")
    b.label((1.05, 0), r"\times", pos="center")
    b.caption = "two circles over the marked point"
