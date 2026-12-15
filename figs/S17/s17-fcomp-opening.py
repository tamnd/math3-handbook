"""S17, Chapter 5, fig:fcomp-opening (index.md).

Two machine boxes in a row: f adds 3, g squares. The input 2 enters f, f(2) = 5 passes to g, and g(5) = 25 leaves.
"""
from mhb.figlib import FULL, figure

f = lambda x: x + 3
g = lambda u: u * u
assert f(2) == 5 and g(f(2)) == 25


@figure("s17-fcomp-opening", size=(FULL, 1.6), aspect="auto", alt="Two boxes in a row. The left box f says add 3, and the right box g says square. The number 2 enters the left box, the number 5 passes from the left box to the right box, and the number 25 leaves the right box.")
def opening(a):
    a.rounded_rect(3, 1, 7, 4, 0.4, color="ink")
    a.label((5, 3.1), "f", pos="center")
    a.text((5, 1.9), "add 3")
    a.rounded_rect(11, 1, 15, 4, 0.4, color="ink")
    a.label((13, 3.1), "g", pos="center")
    a.text((13, 1.9), "square")
    a.arrow((0.5, 2.5), (3, 2.5), color="ink")
    a.label((0.5, 2.5), "2", pos="left")
    a.arrow((7, 2.5), (11, 2.5), color="accent")
    a.label((9, 2.5), "f(2) = 5", pos="above", color="accent", size="footnotesize")
    a.arrow((15, 2.5), (17.5, 2.5), color="accent")
    a.label((17.5, 2.5), "25 = g(5)", pos="right", color="accent")
    a.text((1.7, 4.4), "input", size="footnotesize", color="muted")
    a.text((16.3, 4.4), "output", size="footnotesize", color="muted")
