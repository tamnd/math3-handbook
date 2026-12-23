"""S3, Chapter 5, fig:mt-sevens. A calendar of 5 weeks: the days 1 to 35 in 5 rows of 7, one row for each week. The last day of each week (7, 14, 21, 28, 35) is dark.

Method: squares() of the kit for each day, white or dark, with the day in it. The code checks that the dark days are the products 1 x 7 to 5 x 7.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, check, squares

U = 0.6


ALT = ("A calendar of 5 rows of 7 squares, numbered 1 to 35 row by row: 1 to 7 in the top row, 8 to 14 in the next, "
       "and so on. The squares of the last column, 7, 14, 21, 28 and 35, are coloured.")


@figure("s3-mt-sevens", size=(WIDE, 1.6), alt=ALT)
def sevens(c):
    kid(c, "normalsize")
    dark = []
    for d in range(1, 36):
        i, j = divmod(d - 1, 7)
        fill = FILL if j == 6 else "white"
        squares(c, 1, 1, at=(j * U, -i * U), u=U, fill=fill)
        c.text((j * U + U / 2, -i * U - U / 2), str(d))
        if j == 6:
            dark.append(d)
    check("dark days", dark, [k * 7 for k in range(1, 6)])
