"""S17, Chapter 5, fig:fcomp-split (04-fcomp-split.md).

(a) g(u) = u^2 - 2u - 3 with roots -1 and 3. (b) f(x) = x^2 - 2x with the lines y = 3 (meets at x = -1, 3) and
y = -1 (touches at x = 1).
"""
from mhb.figlib import FULL, figure

g = lambda u: u * u - 2 * u - 3
f = lambda x: x * x - 2 * x
assert g(-1) == g(3) == 0 and f(-1) == f(3) == 3 and f(1) == -1


@figure("s17-fcomp-split", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Left: an upward parabola in the variable u that crosses the horizontal axis at u = -1 and u = 3. Right: an upward parabola with its vertex at (1, -1), a dashed horizontal line at height 3 that meets it at x = -1 and x = 3, and a dashed line at height -1 that touches it at the vertex.")
def split(a, b):
    a.axes(-2.5, 4.5, -4.6, 5.5, xlabel="u", xticks=[1, 2], yticks=[-4, -2, 2, 4], yticklabels=["-4", "", "2", "4"])
    a.label((0, -2), "-2", pos="right", size="footnotesize", gap=2.6)
    a.function(g, -2.1, 4.1, color="ink")
    a.point((-1, 0), "-1", pos="below left", color="accent", lcolor="ink", size="footnotesize")
    a.point((3, 0), "3", pos="below right", color="accent", lcolor="ink", size="footnotesize")
    a.caption = "the outer equation"
    b.axes(-2.5, 4.5, -2, 5.5, xticks=[-1, 1, 3], yticks=[1, 2])
    b.function(f, -1.6, 3.6, color="ink")
    b.segment((-2.3, 3), (4.3, 3), color="accent", dash="dashed")
    b.segment((-2.3, -1), (4.3, -1), color="accent", dash="dashed")
    for p in ((-1, 3), (3, 3), (1, -1)):
        b.point(p, color="accent")
    b.label((4.3, 3), "y = 3", pos="above left", color="accent", size="footnotesize")
    b.label((4.3, -1), "y = -1", pos="above left", color="accent", size="footnotesize")
    b.caption = "the inner equations"
