"""S15, Chapter 11, fig:vieta-rectangles (02-vieta-two-numbers.md).

Five rectangles with the half perimeter 10: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5, with the areas 9, 16, 21,
24 and 25. The rectangle 7 by 3 (area 21) is in the accent colour.
"""
from mhb.figlib import WIDE, figure

SIDES = [(9, 1), (8, 2), (7, 3), (6, 4), (5, 5)]
assert all(u + v == 10 for u, v in SIDES)


@figure("s15-vieta-rectangles", size=(WIDE, 1.5), alt="Five rectangles in a row, from a long thin one 9 by 1 to the square 5 by 5. Each has its area written above it: 9, 16, 21, 24, 25. The rectangle 7 by 3 is highlighted.")
def rectangles(c):
    x = 0.0
    for u, v in SIDES:
        col = "accent" if (u, v) == (7, 3) else "ink"
        c.region([(x, 0), (x + u, 0), (x + u, v), (x, v)], color=col)
        c.polygon([(x, 0), (x + u, 0), (x + u, v), (x, v)], color=col, width=1.0)
        c.label((x + u / 2, 0), str(u), pos="below", size="footnotesize")
        c.label((x + u, v / 2), str(v), pos="right", size="footnotesize")
        c.label((x + u / 2, v), str(u * v), pos="above", size="footnotesize", color=col)
        x += u + 1.6
