"""S24, Chapter 1, fig:twf-abs-floor (04-twf-corners-steps.md).

Left: y = |x| for -3 <= x <= 3, a V with its corner at the origin. Right: y = floor x for -3 <= x < 3: a staircase.
Each step contains its left end (filled dot) and not its right end (open dot), so floor(2) = 2 and floor(-2.3) = -3.
"""
import math

from mhb.figlib import FULL, figure

assert math.floor(2) == 2 and math.floor(2.7) == 2 and math.floor(-2.3) == -3 and math.floor(-0.5) == -1
assert all(abs(-x) == abs(x) for x in (0.5, 2.0, 3.0))

ALT = ("Two panels. Left: the graph of y = |x|, two straight half-lines meeting at a corner at the origin, one with "
       "slope -1 on the left and one with slope 1 on the right. Right: the graph of the floor function, a staircase "
       "of horizontal unit steps at heights -3 to 2. Each step has a filled dot at its left end and an open dot at "
       "its right end; the point (-2.3, -3) is marked on the lowest step but one.")


@figure("s24-twf-abs-floor", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def absfloor(a, b):
    a.view(-3.6, 3.8, -0.8, 3.6)
    a.axes(-3.2, 3.2, 0, 3.2, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3])
    a.function(abs, -3.1, 3.1, n=401, color="accent")
    a.point((0, 0), color="accent")
    a.label((-2, 2), "y = -x", pos="below left", size="footnotesize", color="muted")
    a.label((2, 2), "y = x", pos="below right", size="footnotesize", color="muted")
    a.caption = "$y = |x|$"
    b.view(-3.6, 3.8, -3.6, 2.8)
    b.axes(-3.2, 3.2, -3.2, 2.4, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, 1, 2], zero="")
    for n in range(-3, 3):
        b.segment((n, n), (n + 1, n), color="accent", width=1.2)
        b.point((n, n), color="accent")
        b.point((n + 1, n), color="accent", hollow=True)
    b.point((-2.3, -3), color="ink", r=2.0)
    b.label((-2.3, -3), "(-2.3, -3)", pos="below", size="scriptsize")
    b.caption = r"$y = \lfloor x \rfloor$"
