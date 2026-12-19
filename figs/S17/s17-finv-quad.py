"""S17, Chapter 6, fig:finv-quad (04-finv-restrict.md).

f(x) = (x - 2)^2 - 3. (a) on [2, 5] (solid) with 2 + sqrt(x + 3) on [-3, 6] (dashed).
(b) on [-1, 2] (solid) with 2 - sqrt(x + 3) on [-3, 6] (dashed). Vertex (2, -3) and its image (-3, 2).
"""
import math

from mhb.figlib import FULL, figure

f = lambda x: (x - 2) ** 2 - 3
up = lambda x: 2 + math.sqrt(x + 3)
down = lambda x: 2 - math.sqrt(x + 3)
assert f(5) == 6 and up(6) == 5 and f(-1) == 6 and down(6) == -1
assert f(2) == -3 and up(-3) == 2 and down(-3) == 2


@figure("s17-finv-quad", size=(FULL, 2.9), panels=2, share=False, aspect="equal", alt="Left: the right half of the parabola with the vertex (2, -3), rising to (5, 6), and the dashed curve y = 2 + square root of (x + 3), starting at (-3, 2) and rising to (6, 5). Right: the left half of the parabola, from (-1, 6) down to the vertex, and the dashed curve y = 2 - square root of (x + 3), from (-3, 2) down to (6, -1). The dotted line y = x is the mirror in both.")
def quad(a, b):
    for p, x0, x1, inv, lab, cap in ((a, 2, 5, up, "y = 2 + \\sqrt{x + 3}", "the right half"),
                                     (b, -1, 2, down, "y = 2 - \\sqrt{x + 3}", "the left half")):
        b_ = p is b
        p.axes(-4.2, 7, -4.2, 7, xticks=[-3, 2, 6], yticks=[-3, 2, 6], zero="",
               xticklabels=["-3", "" if b_ else "2", "6"], yticklabels=["-3", "" if b_ else "2", "6"])
        if not b_:
            p.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
        else:
            p.label((2, 0), "2", pos="above", size="footnotesize", gap=2.6)
            p.label((0, 2), "2", pos="right", size="footnotesize", gap=2.6)
        p.segment((-4, -4), (6.8, 6.8), color="muted", dash="dotted")
        p.function(f, x0, x1, color="ink")
        p.function(inv, -3, 6, n=400, color="accent", dash="dashed")
        p.point((2, -3), "(2, -3)", pos="below right", size="footnotesize")
        p.point((-3, 2), "(-3, 2)", pos="above left", color="accent", size="footnotesize")
        if inv is up:
            p.label((-1, inv(-1)), lab, pos="above left", color="accent", size="footnotesize")
        else:
            p.label((4.5, inv(4.5)), lab, pos="below", color="accent", size="footnotesize")
        p.caption = cap
