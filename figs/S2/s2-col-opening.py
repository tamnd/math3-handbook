"""S2, Chapter 6, fig:col-opening. Lan and Ben stand by the board of the school fair. The board says that 468 tickets were sold on Saturday and 357 on Sunday, and asks how many in all.

Method: child() of the kit for Lan and Ben; the board is a rounded rectangle with four lines of text. The code checks the sum 825 that the chapter finds.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, check, child


ALT = ("Lan and Ben stand on the left, next to a board titled Tickets sold. The board lists Saturday 468 and Sunday "
       "357, and under a line, In all with a question mark.")


@figure("s2-col-opening", size=(FULL * 0.75, 2.2), alt=ALT)
def opening(c):
    kid(c)
    child(c, 0.0, 0.0, "Lan", s=1.5)
    child(c, 1.1, 0.0, "Ben", s=1.5)
    x0, x1, y0, y1 = 2.0, 5.4, 0.1, 2.3
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=0.9, fill="white")
    c.rounded_rect(x0 + 0.08, y1 - 0.55, x1 - 0.08, y1 - 0.08, 0.08, color=None, fill=FILL)
    c.text(((x0 + x1) / 2, y1 - 0.32), "Tickets sold", size="large")
    rows = (("Saturday", "468"), ("Sunday", "357"), ("In all", "?"))
    for k, (day, n) in enumerate(rows):
        y = y1 - 0.9 - 0.48 * k
        c.label((x0 + 0.3, y), day, pos="right", size="large", math=False)
        c.label((x1 - 0.3, y), n, pos="left", size="large", math=False)
    c.segment((x0 + 0.25, y1 - 1.6), (x1 - 0.25, y1 - 1.6), color="ink", width=0.6)
    check("in all", 468 + 357, 825)
