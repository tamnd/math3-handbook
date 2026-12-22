"""S17, Chapter 6, fig:finv-hline (01-finv-one-to-one.md).

(a) y = x^3 with the horizontal lines y = -4, 1 and 5; each meets the graph once.
(b) y = x^2 with the line y = 4, which meets the graph at (-2, 4) and (2, 4).
"""
from mhb.figlib import FULL, figure

cbrt = lambda y: y ** (1 / 3) if y >= 0 else -((-y) ** (1 / 3))
for c in (-4, 1, 5):
    assert abs(cbrt(c) ** 3 - c) < 1e-9
assert (-2) ** 2 == 4 and 2 ** 2 == 4


@figure("s17-finv-hline", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt="Left: the rising curve y = x cubed with three dotted horizontal lines; each line meets the curve at one point. Right: the parabola y = x squared and the dotted line y = 4, which meets it at the two points (-2, 4) and (2, 4).")
def hline(a, b):
    a.axes(-2.6, 2.6, -6.5, 6.5, xticks=[-2, -1, 1, 2], yticks=[-4, 4], xticklabels=["-2", "", "1", "2"], yticklabels=["", "4"], halo=True)
    a.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.6)
    a.label((0, -4), "-4", pos="left", size="footnotesize", gap=2.6, halo=True)
    a.function(lambda x: x ** 3, -1.85, 1.85, color="ink")
    for c in (-4, 1, 5):
        a.segment((-2.5, c), (2.5, c), color="muted", dash="dotted")
        a.point((cbrt(c), c), color="accent")
    a.label((1.85, 1.85 ** 3), "y = x^3", pos="left", size="footnotesize")
    a.caption = "one meeting point on each line"
    b.axes(-3, 3, -1, 7, xticks=[-2, -1, 1, 2], yticks=[2, 4, 6], halo=True)
    b.function(lambda x: x * x, -2.55, 2.55, color="ink")
    b.segment((-2.9, 4), (2.9, 4), color="muted", dash="dotted")
    b.point((-2, 4), "(-2, 4)", pos="above left", color="accent", size="footnotesize")
    b.point((2, 4), "(2, 4)", pos="above right", color="accent", size="footnotesize")
    b.label((1.2, 1.44), "y = x^2", pos="right", size="footnotesize")
    b.caption = "two meeting points on one line"
