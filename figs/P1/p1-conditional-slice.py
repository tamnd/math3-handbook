"""P1, Chapter 8, fig:ce-slice. A conditional density as a slice of the joint density, rescaled.

The pair (X, Y) has the joint density e^(-y) on 0 < x < y: X and the gap Y - X are independent exponential times.
Panel (a): the region 0 < x < y shaded in horizontal strips, darker where e^(-y) is larger, and the cut x = 1.
Panel (b): the slice y -> e^(-y) for y > 1 (grey), whose area is f_X(1) = e^(-1), and the conditional density
e^(-(y-1)) (colour). The program checks with the midpoint rule that the slice has the area e^(-1) and that the
rescaled slice has the area 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

Y = 1 + (np.arange(400000) + 0.5) * 40 / 400000
AREA = np.sum(np.exp(-Y)) * 40 / 400000
assert abs(AREA - math.exp(-1)) < 1e-8
assert abs(np.sum(np.exp(-Y) / math.exp(-1)) * 40 / 400000 - 1) < 1e-8

ALT = ("Two panels. (a) The region above the diagonal y = x in the first quadrant, shaded dark near the origin and "
       "lighter higher up, with a vertical cut at x = 1 from the diagonal upward. (b) Against y, a grey curve e to "
       "the minus y for y above 1, low and shaded below, and a coloured curve that starts at height 1 at y = 1 and "
       "decays: the same slice divided by its area.")


@figure("p1-conditional-slice", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.3), aspect="auto", alt=ALT)
def sliced(a, b):
    a.aspect = "equal"
    step = 0.1
    for j in range(40):
        y0, y1 = j * step, (j + 1) * step
        k = 1 - 0.85 * math.exp(-(y0 + y1) / 2)
        col = tint("accent", k)
        a.polygon([(0, y0), (min(y0, 3.6), y0), (min(y1, 3.6), y1), (0, y1)], fill=col, color=col, width=0.2)
    a.axes(0, 3.6, 0, 4, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    a.segment((0, 0), (3.6, 3.6), color="muted", width=style.GRID)
    a.segment((1, 1), (1, 4), color="ink", width=style.CURVE)
    a.label((1, 4), "x = 1", pos="above right", size="footnotesize")
    a.label((2.9, 2.3), "y = x", pos="right", size="footnotesize", color="muted")
    a.caption = r"$f_{X,Y}(x, y) = e^{-y}$"
    xs = np.linspace(1, 5.5, 120)
    b.region([(1, 0)] + [(x, math.exp(-x)) for x in xs] + [(5.5, 0)], color="muted", k=0.75)
    b.axes(0, 5.5, 0, 1.1, xlabel="y", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1])
    b.function(lambda x: math.exp(-x), 1, 5.5, color="muted", width=style.CURVE)
    b.function(lambda x: math.exp(-(x - 1)), 1, 5.5, color="accent", width=style.CURVE)
    b.segment((1, 0), (1, 1), color="accent", width=style.GRID, dash="dashed")
    b.label((1, math.exp(-1)), "e^{-y}", pos="left", size="footnotesize", color="muted")
    b.label((1.8, math.exp(-0.8)), "e^{-(y-1)}", pos="above right", size="footnotesize", color="accent")
    b.arrow((3.3, 0.35), (1.6, 0.08), color="muted", width=style.GRID)
    b.label((3.3, 0.35), r"\text{area } e^{-1}", pos="right", size="scriptsize", color="muted")
    b.caption = r"$f_{Y \mid X}(y \mid 1)$"
