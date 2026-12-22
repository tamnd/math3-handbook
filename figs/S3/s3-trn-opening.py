"""S3, Chapter 4, fig:trn-opening. The opening story: one box of crayons with the crayons in 3 rows of 7. Lan stands at the long side of the table and sees 3 rows of 7; Ben stands at the end and sees 7 rows of 3.

Method: a crayon is a thin rectangle with a pointed tip; the crayons lie in a box (a rounded rectangle) in 3 rows of 7. child() of the kit draws Lan below the long side and Ben at the right end. The code counts the crayons it draws and checks 21.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check, child

ROWS, COLS = 3, 7
DX, DY = 0.42, 0.95


def crayon(c, x, y, w=0.22, h=0.62):
    """A crayon lying with its tip up, the middle of its foot at (x, y)."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color="ink", width=THIN,
              fill=FILL)
    c.polygon([(x - w / 2, y + h), (x + w / 2, y + h), (x, y + h + 0.2)], color="ink", width=THIN, fill="white")


ALT = ("A box of 21 crayons standing in 3 rows of 7, points up. Lan stands below the box, facing its long side, and "
       "Ben stands to the right of the box, at its short end.")


@figure("s3-trn-opening", size=(WIDE, 2.2), alt=ALT)
def opening(c):
    kid(c)
    n = 0
    for i in range(ROWS):
        for j in range(COLS):
            crayon(c, j * DX, -i * DY)
            n += 1
    check("crayons", n, ROWS * COLS)
    w = (COLS - 1) * DX
    c.rounded_rect(-0.35, -(ROWS - 1) * DY - 0.2, w + 0.35, 1.0, 0.12, color="ink", width=LINE)
    child(c, w / 2, -(ROWS - 1) * DY - 2.3, "Lan", s=1.4)
    child(c, w + 1.6, -1.3, "Ben", s=1.4)
