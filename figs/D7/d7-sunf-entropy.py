"""D7, Chapter 7, fig:sunf-entropy. The binary entropy h with the values at x and at x^2, for x = 0.8 and x = 0.4.
Checked: the four values to three decimals, the rise in (a) and the fall in (b)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402


def h(x):
    return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)


for x, v in ((0.8, 0.722), (0.64, 0.943), (0.4, 0.971), (0.16, 0.634)):
    assert abs(h(x) - v) < 0.0005
assert h(0.64) > h(0.8) and h(0.16) < h(0.4)

ALT = ("Two panels with the graph of the binary entropy function, an arch from 0 to 1 with the top 1 at one half. On the "
       "left the points at 0.8 and 0.64 are marked, and the second is higher. On the right the points at 0.4 and 0.16 "
       "are marked, and the second is lower.")


@figure("d7-sunf-entropy", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for c, x in ((a, 0.8), (b, 0.4)):
        c.axes(0, 1, 0, 1, xlabel="", ylabel="h", xticks=sorted((0, x * x, x, 1)), yticks=[0, 0.5, 1], over=0.08)
        c.curve([(0.5 - 0.5 * math.cos(math.pi * k / 200), h(0.5 - 0.5 * math.cos(math.pi * k / 200)))
                 for k in range(201)])
        for t in (x, x * x):
            c.helper((t, 0), (t, h(t)))
        c.point((x, h(x)), "h(x)", pos="above right" if x > 0.5 else "above", hollow=True)
        c.point((x * x, h(x * x)), "h(x^2)", pos="above right" if x > 0.5 else "below right")
