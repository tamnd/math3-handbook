"""S17, Chapter 11, fig:rfn-sketch (05-rfn-sketch.md).

(a) (x - 1)/(x^2 - 4). (b) x^2/(x^2 - 1).
"""
from mhb.figlib import FULL, figure

f = lambda x: (x - 1) / (x * x - 4)
g = lambda x: x * x / (x * x - 1)
assert f(0) == 0.25 and f(1) == 0 and f(-3) < 0 and f(3) > 0
assert g(0) == 0 and g(2) > 1 and g(0.5) < 0


@figure("s17-rfn-sketch", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt="Left: a graph with the dotted vertical asymptotes x = -2 and x = 2. The left branch is below the x-axis, the middle branch falls from the top to the bottom and crosses the x-axis at 1, and the right branch is above the axis. Right: a graph with the dotted lines x = -1, x = 1 and y = 1. The outer branches lie above y = 1, and the middle branch hangs below the axis with its top at the origin.")
def sketch(a, b):
    a.axes(-5, 5, -3, 3, xticks=[-2, 1, 2], yticks=[-2, 2], xticklabels=["", "", ""])
    for x, pos in ((-2, "below right"), (1, "below left"), (2, "below right")):
        a.label((x, 0), f"{x}", pos=pos, size="footnotesize", gap=2.6)
    for v in (-2, 2):
        a.segment((v, -3), (v, 3), dash="dotted")
    for x0, x1 in ((-5, -2.03), (-1.97, 1.97), (2.03, 5)):
        a.function(f, x0, x1, n=400, ymax=3, color="accent")
    a.caption = "$y = (x - 1)/(x^2 - 4)$"
    b.axes(-4, 4, -4, 5, xticks=[-1, 1, 3], yticks=[-2, 1, 3], xticklabels=["", "", "3"], yticklabels=["-2", "", "3"])
    for x, pos in ((-1, "below left"), (1, "below right")):
        b.label((x, 0), f"{x}", pos=pos, size="footnotesize", gap=2.6)
    b.label((0, 1), "1", pos="left", size="footnotesize", gap=2.6, halo=True)
    for v in (-1, 1):
        b.segment((v, -4), (v, 5), dash="dotted")
    b.segment((-4, 1), (4, 1), dash="dotted")
    for x0, x1 in ((-4, -1.02), (-0.98, 0.98), (1.02, 4)):
        b.function(g, x0, x1, n=400, ymax=5, color="accent")
    b.caption = "$y = x^2/(x^2 - 1)$"
