"""S20, Chapter 8, fig:dmn-gauss-step (02-dmn-principle.md).

A staircase of unit squares: column k (k = 1..6) holds k squares, from x = k - 1 to k. Columns 1 to 5 are light
(1 + 2 + 3 + 4 + 5 = 15 squares, the induction hypothesis); column 6 is dark (6 squares, the new term). Braces
mark the old staircase and the new column.
"""
from mhb.figlib import figure

cells = [(k, j) for k in range(1, 7) for j in range(k)]
assert len([q for q in cells if q[0] <= 5]) == 15 and len(cells) == 21


@figure("s20-dmn-gauss-step", size=(3.6, 2.4), alt="A staircase of squares with columns of 1, 2, 3, 4 and 5 light squares, and a sixth column of 6 dark squares on the right. A brace below the light part says 15 and a brace beside the dark column says 6.")
def gauss_step(c):
    for k, j in cells:
        x = k - 1
        c.region([(x, j), (x + 1, j), (x + 1, j + 1), (x, j + 1)], color="accent", k=0.3 if k == 6 else 0.85,
                 edge="ink")
    c.brace((5, -0.15), (0, -0.15), r"1 + 2 + \dots + 5 = 15", size="footnotesize")
    c.brace((6.15, 6), (6.15, 0), r"6", size="footnotesize")
