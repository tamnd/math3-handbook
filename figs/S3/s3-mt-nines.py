"""S3, Chapter 5, fig:mt-nines. (a) 4 rods of ten with the top square of each rod white, so each rod shows 9, and 40 - 4 = 36 under the rods (this is 4 x 9). (b) The table of 9, from 1 x 9 = 9 to 10 x 9 = 90, in one column.

Method: rod() of the kit, then a white square drawn over the top square of each rod. The table is ten labels, one under the other. The code checks that the full squares are 36 and that the digits of each product up to 9 x 9 add up to 9.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import LINE, check, rod

U = 0.2


ALT = ("(a) 4 upright rods of ten, each with its top square left white and the other 9 coloured; under them, 40 "
       "minus 4 equals 36. (b) A column of 10 lines, from 1 times 9 equals 9 down to 10 times 9 equals 90; the "
       "products read 9, 18, 27, 36, 45, 54, 63, 72, 81, 90.")


@figure("s3-mt-nines", size=(FULL, 2.4), panels=2, ratios=(1, 1), alt=ALT)
def nines(a, b):
    kid(a)
    kid(b, "normalsize")
    full = 0
    for k in range(4):
        x = k * (U + 0.35)
        rod(a, x, 0.0, U)
        y = 9 * U
        a.polygon([(x, y), (x + U, y), (x + U, y + U), (x, y + U)], color="ink", width=LINE, fill="white")
        full += 9
    check("full squares", full, 36)
    a.label((1.5 * (U + 0.35) + U / 2, -0.5), r"40 - 4 = 36", pos="center")
    for n in range(1, 11):
        b.label((0.0, -n * 0.36), rf"{n} \times 9 = {9 * n}", pos="right")
        if n < 10:
            check(f"digits of {9 * n}", sum(map(int, str(9 * n))), 9)
