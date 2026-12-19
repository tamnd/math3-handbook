"""S17, Chapter 4, fig:abs-pieces (04-abs-pieces.md).

(a) f = x^2 for x < 1, 2 - x for x >= 1, join at (1, 1). (b) g = x + 1 for x < 0, x^2 for x >= 0: open dot (0, 1),
filled dot (0, 0).
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x if x < 1 else 2 - x
g = lambda x: x + 1 if x < 0 else x * x
assert f(1) == 1 and f(-2) == 4 and f(3) == -1 and g(0) == 0


@figure("s17-abs-pieces", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a piece of the parabola y = x squared to the left of x = 1, joined at (1, 1) to a falling half-line. Right: a rising half-line that ends at an open dot at (0, 1), and a piece of the parabola y = x squared that starts at a filled dot at the origin.")
def pieces(a, b):
    a.axes(-2.3, 3.5, -1.5, 4.5, xticks=[-2, -1, 1, 2, 3], yticks=[-1, 1, 2, 3, 4])
    a.function(lambda x: x * x, -2.1, 1, color="ink")
    a.segment((1, 1), (3.4, -1.4), color="ink")
    a.point((1, 1), "(1, 1)", pos="above right", color="accent", size="footnotesize")
    a.caption = "the pieces of $f$ join"
    b.axes(-3, 2.3, -2, 4.5, xticks=[-3, -2, -1, 1, 2], yticks=[-2, -1, 1, 2, 3, 4], yticklabels=["-2", "-1", "", "2", "3", "4"])
    b.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    b.segment((-2.9, -1.9), (0, 1), color="ink")
    b.function(lambda x: x * x, 0, 2.1, color="ink")
    b.point((0, 1), color="ink", hollow=True)
    b.point((0, 0), color="accent")
    b.caption = "the graph of $g$ jumps"
