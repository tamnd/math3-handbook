"""S17, Chapter 1, fig:dom-opening (index.md).

(a) A machine box with the rule 2x + 3: the inputs 5 and -2 enter on the left, and the outputs 13 and -1 leave on
the right. (b) The pairs (-2, -1), (0, 3), (2, 7), (5, 13) on the line y = 2x + 3.
"""
from mhb.figlib import FULL, figure

f = lambda x: 2 * x + 3
PAIRS = [(-2, -1), (0, 3), (2, 7), (5, 13)]
assert all(f(x) == y for x, y in PAIRS)


@figure("s17-dom-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.0, 1.0), alt="Left: a box labelled double and add 3. Arrows bring the numbers 5 and -2 in from the left, and arrows take 13 and -1 out on the right. Right: four points on a rising line, at (-2, -1), (0, 3), (2, 7) and (5, 13).")
def opening(a, b):
    a.rounded_rect(3, 1, 7, 5, 0.4, color="ink")
    a.text((5, 3.6), "double,")
    a.text((5, 2.4), "then add 3")
    a.arrow((0, 4), (3, 4), color="ink")
    a.arrow((0, 2), (3, 2), color="ink")
    a.label((0, 4), "5", pos="left")
    a.label((0, 2), "-2", pos="left")
    a.arrow((7, 4), (10, 4), color="accent")
    a.arrow((7, 2), (10, 2), color="accent")
    a.label((10, 4), "13", pos="right", color="accent")
    a.label((10, 2), "-1", pos="right", color="accent")
    a.text((1.5, 5.4), "input", size="footnotesize", color="muted")
    a.text((8.5, 5.4), "output", size="footnotesize", color="muted")
    a.caption = "the machine"
    b.axes(-3, 6, -2, 14, xticks=[2, 4], yticks=[4, 8, 12], grid=True, halo=True)
    b.function(f, -2.5, 5.5, color="ink")
    for p in PAIRS:
        b.point(p, color="accent")
    b.label((5, 13), "(5, 13)", pos="left", size="footnotesize", halo=True)
    b.label((-2, -1), "(-2, -1)", pos="below right", size="footnotesize")
    b.caption = "the points (input, output)"
