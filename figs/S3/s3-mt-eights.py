"""S3, Chapter 5, fig:mt-eights. Doubling three times: three rows of square strips. The first row is 3 groups of 2 squares, the second 3 groups of 4, the third 3 groups of 8, with the multiplication at the left of each row.

Method: squares() of the kit, one strip of 1 by n squares for each group, with a gap between the groups; the groups of a row follow each other, and the rows line up at the left. The code checks the products 6, 12 and 24.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, squares

U, GAP, ROW = 0.24, 0.3, 0.75
X0 = 2.6


ALT = ("Three rows of square strips, each with its multiplication at the left. Top: 3 times 2 equals 6, with 3 "
       "strips of 2 squares. Middle: 3 times 4 equals 12, with 3 strips of 4. Bottom: 3 times 8 equals 24, with 3 "
       "strips of 8. Each strip is twice as long as the one above.")


@figure("s3-mt-eights", size=(FULL, 1.3), alt=ALT)
def eights(c):
    kid(c)
    for i, n in enumerate((2, 4, 8)):
        y = -i * ROW
        c.label((1.1, y - U / 2), rf"3 \times {n} = {3 * n}", pos="center")
        count = 0
        for g in range(3):
            squares(c, 1, n, at=(X0 + g * (n * U + GAP), y), u=U)
            count += n
        check(f"3 groups of {n}", count, {2: 6, 4: 12, 8: 24}[n])
