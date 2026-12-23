"""S3, Chapter 11, fig:tws-opening. Lan's note of 50 on the left and the 3 notebooks that she buys on the right, each with a price tag of 8.

Method: note() of the kit for the note; each notebook is a rounded rectangle with a band at its spine and lines for writing, and its tag is a small rounded rectangle with the price. The code checks the cost 3 x 8 = 24 and the change 50 - 24 = 26.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, LIGHT, LINE, THIN, check, note

PRICE, COUNT, PAID = 8, 3, 50


def notebook(c, x, y, w=1.0, h=1.35):
    c.rounded_rect(x, y, x + w, y + h, 0.06, color="ink", width=LINE, fill=LIGHT)
    c.rounded_rect(x, y, x + 0.16, y + h, 0.04, color="ink", width=THIN, fill=FILL)
    for k in range(4):
        yy = y + 0.3 + k * 0.22
        c.segment((x + 0.3, yy), (x + w - 0.12, yy), color="muted", width=THIN)


ALT = ("On the left, a 50 note. On the right, 3 notebooks in a row, each with lines for writing and a price tag of "
       "8 at its top corner.")


@figure("s3-tws-opening", size=(FULL, 1.5), alt=ALT)
def opening(c):
    kid(c)
    check("cost", COUNT * PRICE, 24)
    check("change", PAID - COUNT * PRICE, 26)
    note(c, (0.0, 0.7), PAID)
    for k in range(COUNT):
        x = 2.0 + k * 1.45
        notebook(c, x, 0.0)
        c.rounded_rect(x + 0.55, 1.15, x + 1.15, 1.6, 0.08, color="ink", width=THIN, fill="white")
        c.label((x + 0.85, 1.375), str(PRICE), pos="center", math=False)
