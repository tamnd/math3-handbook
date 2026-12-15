"""S17, Chapter 4, fig:abs-frac (05-abs-steps.md).

y = x - floor(x) for -2 <= x < 3: teeth from a filled dot at height 0 to an open dot at height 1.
"""
import math

from mhb.figlib import WIDE, figure

fr = lambda x: x - math.floor(x)
assert abs(fr(3.7) - 0.7) < 1e-12 and abs(fr(-3.7) - 0.3) < 1e-12 and all(0 <= fr(x / 7) < 1 for x in range(-20, 20))


@figure("s17-abs-frac", size=(WIDE, 1.8), aspect="auto", alt="A sawtooth graph from x = -2 to x = 3: five equal rising segments, each starting at a filled dot on the x-axis at an integer and ending at an open dot at height 1 above the next integer.")
def frac(a):
    a.axes(-2.4, 3.4, -0.4, 1.5, xticks=[-2, -1, 1, 2, 3], yticks=[1], yticklabels=[""], zero="")
    a.segment((-2.4, 1), (3.3, 1), color="muted", dash="dotted", width=0.5)
    a.label((3.3, 1), "y = 1", pos="right", size="footnotesize")
    for n in range(-2, 3):
        a.segment((n, 0), (n + 1, 1), color="ink")
        a.point((n, 0), color="ink")
        a.point((n + 1, 1), color="ink", hollow=True)
