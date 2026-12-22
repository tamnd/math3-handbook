"""S3, Chapter 4, fig:trn-square. The multiplication square from 1 x 1 to 10 x 10. The headings 1 to 10 run along the top and down the left side. The rows and columns of 2, 5 and 10 are dark, and the squares of the diagonal (1 x 1, 2 x 2, up to 10 x 10) have a thick outline.

Method: a grid of 11 by 11 cells; cell (i, j) holds i x j. The heading cells are light, the cells with a factor of 2, 5 or 10 among i and j are dark (the fill of the kit), and the rest are white. The code checks that the dark cells are 51, and that the cells not dark and not on the diagonal are 2 x 21 = 42 (21 pairs of twins), so 21 + 7 = 28 facts are left to learn after the tables of 2, 5 and 10.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LIGHT, check

U = 0.56
KNOWN = (2, 5, 10)


def cell(c, i, j, fill, width=0.4):
    x, y = j * U, -i * U
    c.polygon([(x, y), (x + U, y), (x + U, y - U), (x, y - U)], color="ink", width=width, fill=fill)


ALT = ("A grid with a times sign in the top left corner, the numbers 1 to 10 along the top and down the left side, "
       "and in each cell the product of its row and column. The rows and columns of 2, 5 and 10 are dark. A thick "
       "outline runs down the diagonal: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100.")


@figure("s3-trn-square", size=(WIDE, 3.4), alt=ALT)
def square(c):
    kid(c, "small")
    dark = other = 0
    for k in range(1, 11):
        cell(c, 0, k, LIGHT)
        cell(c, k, 0, LIGHT)
        c.text((k * U + U / 2, -U / 2), str(k))
        c.text((U / 2, -k * U - U / 2), str(k))
    c.label((U / 2, -U / 2), r"\times", pos="center")
    for i in range(1, 11):
        for j in range(1, 11):
            known = i in KNOWN or j in KNOWN
            dark += known
            other += (not known) and i != j
            cell(c, i, j, FILL if known else "white")
            c.text((j * U + U / 2, -i * U - U / 2), str(i * j))
    for k in range(1, 11):
        cell(c, k, k, None, width=1.6)
    check("dark cells", dark, 51)
    check("cells left off the diagonal", other, 42)
