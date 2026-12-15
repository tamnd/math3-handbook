"""S20, Chapter 8, fig:dmn-odd-step (03-dmn-sums.md).

A 5 by 5 square of unit cells. The cells (x, y) with x, y < 4 are light (the 4 by 4 square, 16 cells, the induction
hypothesis). The cells with max(x, y) = 4 are dark: an L-shaped strip of 2 * 4 + 1 = 9 cells.
"""
from mhb.figlib import figure

old = [(x, y) for x in range(4) for y in range(4)]
new = [(x, y) for x in range(5) for y in range(5) if max(x, y) == 4]
assert len(old) == 16 and len(new) == 9 and len(old) + len(new) == 25


@figure("s20-dmn-odd-step", size=(2.4, 2.4), alt="A square of 5 by 5 cells. The 4 by 4 square in the lower left corner is light. The 9 cells of the top row and the right column are dark and form an L shape.")
def odd_step(c):
    for x, y in old + new:
        c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent",
                 k=0.3 if (x, y) in new else 0.85, edge="ink")
    c.brace((4, -0.15), (0, -0.15), "4", size="footnotesize")
    c.brace((5.15, 5), (5.15, 0), "5", size="footnotesize")
