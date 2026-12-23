"""S3, Chapter 8, fig:bts-opening. The school trip: three buses in a row, each with the number 32 of its seats on its side.

Method: a bus is a rounded rectangle with a row of windows, a door, two wheels and the label 32 under the windows. The code checks that the three buses have 3 x 32 = 96 seats.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

SEATS = 32


def bus(c, x, y):
    c.rounded_rect(x, y, x + 3.2, y + 1.5, 0.18, color="ink", width=LINE, fill=FILL)
    for k in range(5):
        wx = x + 0.2 + k * 0.5
        c.rounded_rect(wx, y + 0.85, wx + 0.38, y + 1.3, 0.05, color="ink", width=THIN, fill="white")
    c.rounded_rect(x + 2.75, y + 0.2, x + 3.05, y + 1.3, 0.05, color="ink", width=THIN, fill="white")
    for wx in (x + 0.65, x + 2.45):
        c.circle((wx, y), 0.24, color="ink", width=LINE, fill="white")
    c.label((x + 1.3, y + 0.5), str(SEATS), pos="center", size="Large")
    return SEATS


ALT = ("Three buses side by side, each with a row of 5 windows, a door at the front, two wheels, and the number 32 "
       "on its side.")


@figure("s3-bts-opening", size=(FULL, 1.1), alt=ALT)
def opening(c):
    kid(c)
    seats = sum(bus(c, k * 3.7, 0.0) for k in range(3))
    check("seats", seats, 96)
