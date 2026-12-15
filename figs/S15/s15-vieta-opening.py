"""S15, Chapter 11, fig:vieta-opening (index.md).

(a) A rectangle 7 by 3 (half perimeter 10, area 21), with a dashed cut at 5 that marks off a strip 2 by 3.
(b) The strip turned and moved on top of the part 5 by 3: a square of side 5 without a corner square of side 2.
"""
from mhb.figlib import FULL, figure

assert 7 + 3 == 10 and 7 * 3 == 21 == 5 * 5 - 2 * 2


@figure("s15-vieta-opening", size=(FULL, 2.0), panels=2, alt="Two panels. In the first, a rectangle 7 wide and 3 high, with a dashed vertical line at 5 that cuts off a strip 2 wide on the right. In the second, the part 5 by 3 with the strip placed on top of it, now 3 wide and 2 high, so that the figure is a 5 by 5 square with an empty 2 by 2 corner at the top right, drawn dashed.")
def opening(a, b):
    a.region([(0, 0), (5, 0), (5, 3), (0, 3)], color="accent")
    a.region([(5, 0), (7, 0), (7, 3), (5, 3)], color="ink")
    a.polygon([(0, 0), (7, 0), (7, 3), (0, 3)], color="accent", width=1.2)
    a.segment((5, 0), (5, 3), color="ink", dash="dashed")
    a.brace((7, 0), (0, 0), "7", size="footnotesize")
    a.brace((0, 0), (0, 3), "3", size="footnotesize")
    a.label((6, 3), "2", pos="above", size="footnotesize")
    a.label((2.5, 1.5), "21", pos="center")
    a.segment((0, 5.2), (0.01, 5.2), color="light")  # keeps the two panels at the same height
    a.caption = "a rectangle 7 by 3"
    b.region([(0, 0), (5, 0), (5, 3), (0, 3)], color="accent")
    b.region([(0, 3), (3, 3), (3, 5), (0, 5)], color="ink")
    b.polygon([(0, 0), (5, 0), (5, 3), (3, 3), (3, 5), (0, 5)], color="accent", width=1.2)
    b.segment((0, 3), (3, 3), color="ink", dash="dashed")
    b.path([(3, 5), (5, 5), (5, 3)], color="muted", dash="dashed")
    b.brace((5, 0), (0, 0), "5", size="footnotesize")
    b.brace((0, 0), (0, 5), "5", size="footnotesize")
    b.label((4, 4), "2 \\times 2", pos="center", size="footnotesize", color="muted")
    b.caption = "$25 - 4 = 21$"
