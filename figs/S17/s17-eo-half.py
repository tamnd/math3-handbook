"""S17, Chapter 3, fig:eo-half (03-eo-algebra.md).

(a) y = x/(x^2 + 1) for 0 <= x <= 6, top (1, 1/2). (b) the same with the half turn for -6 <= x <= 0 (dashed),
bottom (-1, -1/2).
"""
from mhb.figlib import FULL, figure

f = lambda x: x / (x * x + 1)
assert f(1) == 0.5 and all(f(x) <= 0.5 for x in [0, 0.5, 0.99, 1.01, 2, 6])


@figure("s17-eo-half", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: a curve that starts at the origin, rises to its top at (1, 1/2) and then falls slowly towards the x-axis. Right: the same curve, and a dashed copy turned by half a turn about the origin, with its bottom at (-1, -1/2).")
def half(a, b):
    for p in (a, b):
        p.axes(-6.3, 6.3, -0.75, 0.75, xticks=[-4, -2, 2, 4], yticks=[-0.5, 0.5],
               yticklabels=["-\\frac12" if p is a else "", "\\frac12"])
        p.function(f, 0, 6.3, color="ink")
        p.point((1, 0.5), color="accent")
    b.function(f, -6.3, 0, color="accent", dash="dashed")
    b.label((0, -0.5), "-\\frac12", pos="right", size="footnotesize", gap=2.6)
    b.point((-1, -0.5), color="accent")
    a.caption = "the half for $x \\ge 0$"
    b.caption = "with its half turn"
