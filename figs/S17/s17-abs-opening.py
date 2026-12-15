"""S17, Chapter 4, fig:abs-opening (index.md).

(a) y = |x - 3| with the corner (3, 0). (b) The taxi fare F(d) = 10 + 2 ceil(d) for 0 < d <= 5: open dot at the left
end and filled dot at the right end of each step.
"""
import math

from mhb.figlib import FULL, figure

F = lambda d: 10 + 2 * math.ceil(d)
assert F(3) == 16 and F(3.2) == 18 and F(0.5) == 12 and F(5) == 20


@figure("s17-abs-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a V-shaped graph with its corner at (3, 0) on the x-axis. Right: a staircase of five steps for the taxi fare, at heights 12, 14, 16, 18 and 20, each with an open dot at its left end and a filled dot at its right end.")
def opening(a, b):
    a.axes(-1, 7, -0.6, 4.5, xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4])
    a.function(lambda x: abs(x - 3), -0.9, 7, n=401, color="ink")
    a.point((3, 0), color="accent")
    a.caption = "$y = |x - 3|$"
    b.axes(0, 5.5, 0, 22, xlabel="d", ylabel="F", xticks=[1, 2, 3, 4, 5], yticks=[10, 12, 14, 16, 18, 20])
    for k in range(1, 6):
        h = F(k)
        b.segment((k - 1, h), (k, h), color="ink")
        b.point((k - 1, h), color="ink", hollow=True)
        b.point((k, h), color="ink")
    b.caption = "the taxi fare"
