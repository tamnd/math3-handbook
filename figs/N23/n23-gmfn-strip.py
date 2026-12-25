"""N23, Chapter 1, fig:gmfn-strip. The strip of the hypothesis of the theorem of Wielandt and one step to the left.

The bounded strip is 1 <= Re z < 2. The rule v(z) = v(z + 1)/z carries the bound from z + 1 to z. In the strip
0 <= Re z <= 1 the factor 1/|z| is at most 1 outside the half-disc |z| < 1, and it is not bounded inside. The program
checks this on a grid, and that the arrow goes from a point of the dark strip to a point one step to the left.
"""

import math

from mhb.figlib import FULL, figure

H = 1.5
START, END = (1.55, 1.15), (0.55, 1.15)

assert abs(START[0] - 1 - END[0]) < 1e-12 and START[1] == END[1] and 1 <= START[0] < 2
for _i in range(21):
    for _j in range(-40, 41):
        _r = math.hypot(_i / 20, _j / 20)
        assert _r < 1 or 1 / _r <= 1
assert math.hypot(*END) > 1

ALT = ("A part of the complex plane, divided into vertical strips of the width 1. The strip with real part from 1 to 2 is "
       "dark, and the strips on its two sides are lighter. An arrow goes from the point z + 1 in the dark strip to the "
       "point z one unit to the left. In the strip with real part from 0 to 1 the right half of the unit disc is "
       "marked. There are dots at 0, -1 and -2.")


@figure("n23-gmfn-strip", size=(FULL * 0.8, 2.6), alt=ALT)
def strip(c):
    for a, k in ((-2, 0.96), (-1, 0.92), (0, 0.86), (1, 0.6), (2, 0.86)):
        c.region([(a, -H), (a + 1, -H), (a + 1, H), (a, H)], color="series1", k=k)
    for a in range(-2, 4):
        c.segment((a, -H), (a, H), color="series1", width=0.5, dash="dashed" if a == 2 else "solid")
    half = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(-90, 91, 3)]
    c.region(half, color="series2", k=0.75)
    c.path(half, color="series2", width=1.0)
    c.axes(-2.4, 3.3, -H, H, xlabel=r"\operatorname{Re} z", ylabel=r"\operatorname{Im} z", xticks=[],
           yticks=[], over=0.2, zero="")
    for a in (1, 2):
        c.label((a, 0), str(a), pos="below right", size="footnotesize", gap=3)
    c.points([(0, 0), (-1, 0), (-2, 0)], color="ink", r=2.0)
    for a in (0, -1, -2):
        c.label((a, 0), str(a), pos="below left", size="footnotesize", gap=3)
    c.arrow(START, END, color="ink", width=0.9)
    c.point(START, label="z + 1", pos="below", color="ink", size="scriptsize")
    c.point(END, label="z", pos="above", color="ink", size="scriptsize")
    c.label((0.52, -0.38), "|z| < 1", pos="center", size="scriptsize", color="series2")
