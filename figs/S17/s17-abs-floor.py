"""S17, Chapter 4, fig:abs-floor (05-abs-steps.md).

y = floor(x) for -3 <= x < 3: steps [n, n + 1) at height n, filled dot at the left end, open dot at the right end.
"""
import math

from mhb.figlib import WIDE, figure

assert math.floor(-3.7) == -4 and math.floor(2.99) == 2 and math.floor(-0.5) == -1


@figure("s17-abs-floor", size=(WIDE, 2.4), aspect="auto", alt="A staircase of six horizontal steps from x = -3 to x = 3, at heights -3, -2, -1, 0, 1 and 2. Each step has a filled dot at its left end and an open dot at its right end.")
def floor(a):
    a.axes(-3.4, 3.4, -3.4, 3, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, -1, 1, 2], yticklabels=["-3", "-2", "", "1", "2"], zero="")
    for n in range(-3, 3):
        a.segment((n, n), (n + 1, n), color="ink", width=1.2)
        a.point((n, n), color="ink")
        a.point((n + 1, n), color="ink", hollow=True)
