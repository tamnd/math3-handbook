"""S21, Chapter 10, fig:bay-opening (index.md).

The 585 positive results among 10 000 people, for base rate 1%, sensitivity 90% and specificity 95%, drawn as a
grid of 13 rows of 45 squares. The 90 ill people fill the top 2 rows, and the 495 healthy people fill the other
11 rows. So the share of ill people among the positives is 2/13.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

N = 10_000
ill = N // 100
true_pos = ill * 9 // 10
false_pos = (N - ill) * 5 // 100
COLS, ROWS = 45, 13
assert (true_pos, false_pos) == (90, 495) and COLS * ROWS == true_pos + false_pos
assert true_pos == 2 * COLS and F(true_pos, true_pos + false_pos) == F(2, 13)


@figure("s21-bay-opening", size=(FULL * 0.9, 1.9), alt="A grid of 585 small squares in 13 rows of 45. The top 2 rows, 90 squares, are dark and stand for the ill people with a positive result. The other 11 rows, 495 squares, are light and stand for the healthy people with a positive result.")
def opening(c):
    s = 1.0
    for r in range(ROWS):
        y0 = (ROWS - 1 - r) * s
        col = tint("accent", 0.15) if r < 2 else tint("accent", 0.75)
        for k in range(COLS):
            x0 = k * s
            c.polygon([(x0 + 0.1, y0 + 0.1), (x0 + 0.9, y0 + 0.1), (x0 + 0.9, y0 + 0.9), (x0 + 0.1, y0 + 0.9)],
                      fill=col, color=None)
    c.brace((COLS + 0.4, ROWS * s), (COLS + 0.4, (ROWS - 2) * s), r"90\ \text{ill}", size="footnotesize")
    c.brace((COLS + 0.4, (ROWS - 2) * s), (COLS + 0.4, 0), r"495\ \text{healthy}", size="footnotesize")
