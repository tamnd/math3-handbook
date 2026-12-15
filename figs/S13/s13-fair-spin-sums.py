"""S13, Chapter 10, fig:fair-spin-sums. Two spinners with the numbers 1 to 4 on equal parts, and the table of the 16
sums. Mai wins with a sum of 6 or more (shaded), Leo with a sum of 4 or less (white), and a sum of 5 is a draw
(circled)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import spinner, table

Q = Fraction(1, 4)
PARTS = [(Q, r"1", 1.0), (Q, r"2", 1.0), (Q, r"3", 1.0), (Q, r"4", 1.0)]


@figure("s13-fair-spin-sums", size=(FULL, 2.0), alt="Left: two spinners, each with four equal parts numbered 1, 2, 3 and 4. Right: a table with spinner 1 from 1 to 4 down the left and spinner 2 from 1 to 4 across the top; each cell holds the sum. The six cells with a sum of 6, 7 or 8 are shaded for Mai. The four cells with the sum 5 run along a diagonal and are circled as draws. The other six cells, with a sum of 2, 3 or 4, are white for Leo.")
def spin_sums(c):
    pairs = [(a, b) for a in range(1, 5) for b in range(1, 5)]
    mai = {(a, b) for (a, b) in pairs if a + b >= 6}
    leo = {(a, b) for (a, b) in pairs if a + b <= 4}
    draw = {(a, b) for (a, b) in pairs if a + b == 5}
    assert (len(mai), len(leo), len(draw)) == (6, 6, 4)
    for x, name in ((0.6, "spinner 1"), (2.0, "spinner 2")):
        spinner(c, (x, 0.0), 0.55, PARTS, start=90, pointer=20, size="footnotesize")
        c.text((x, -0.7), name, pos="below", size="footnotesize")
    rows = [[r"+"] + [str(b) for b in range(1, 5)]] + [[str(a)] + [str(a + b) for b in range(1, 5)]
                                                       for a in range(1, 5)]
    centre = table(c, rows, at=(3.2, 0.85), cw=0.42, rh=0.34, size="footnotesize", top=True, shade=mai)
    for (a, b) in draw:
        c.circle(centre(a, b), 0.12, color="ink", width=0.6)
