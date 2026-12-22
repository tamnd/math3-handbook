"""S3, Chapter 8, fig:bts-line. A number line from 0 to 120 with a tick at each ten and a number at each twenty; 4 x 20 is written over 80, 4 x 30 over 120, and the product 92 is marked in the accent between them.

Method: line_with_ticks() of the kit; the two products are labels over their ticks and mark() of the kit marks 92 above the line. The code checks that 92 is between 80 and 120.
"""
from mhb.figlib import FILL, FULL, figure
from mhb.figlib.school import kid

from s3kit import LIGHT, check, line_with_ticks, mark


ALT = ("A number line from 0 to 120 with a tick at each ten and the numbers 0, 20, 40 and so on up to 120. Above 80 "
       "is written 4 times 20, and above 120, 4 times 30. The part from 80 to 120 is shaded, and a coloured mark at "
       "92 is labelled 92.")


@figure("s3-bts-line", size=(FULL, 1.1), alt=ALT)
def line(c):
    kid(c, "normalsize")
    X = line_with_ticks(c, 0, 120, 0.1, 10, every=2)
    c.polygon([(X(80), -0.1), (X(120), -0.1), (X(120), 0.1), (X(80), 0.1)], color=None, fill=LIGHT, layer=FILL)
    c.label((X(80), 0.25), r"4 \times 20", pos="above")
    c.label((X(120), 0.25), r"4 \times 30", pos="above")
    mark(c, X(92), 0.0, "92", below=False, color="accent")
    check("between", 4 * 20 < 4 * 23 < 4 * 30, True)
