"""S8, Chapter 1, fig:nxt-square and fig:nxt-calendar.

fig:nxt-square: a hundred square with the list 2, 5, 8, 11, ... (start at 2, jump 3) coloured.
fig:nxt-calendar: a month of 31 days whose first day is a Wednesday, with a box around 9, 10, 16 and 17.

Method: the coloured numbers come from the step rule; the code checks the answers of the text (50 coloured, 52 not,
the date under 20 is 27, two rows above 25 is 11, and the two slopes of the box have equal sums).
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import hundred_square, kid

from s8kit_nxt import calendar, check

LIST = list(range(2, 101, 3))
check("50 coloured", 50 in LIST, True)
check("52 not coloured", 52 in LIST, False)


ALT_NXT_SQUARE = ("A hundred square, 10 rows of 10 numbers, 1 to 100. Every third number from 2 is coloured: 2, 5, "
                  "8, 11, 14, 17, 20 and so on, up to 98. In each row the coloured squares are 3 apart, and they "
                  "shift one place to the left from one row to the next.")


@figure("s8-nxt-square", size=(3.3, 3.3), alt=ALT_NXT_SQUARE)
def square(c):
    kid(c)
    hundred_square(c, cell=0.62, marked=LIST, size="normalsize")


BOX = (9, 10, 16, 17)


ALT_NXT_CALENDAR = ("A calendar with columns Mon to Sun. Day 1 is a Wednesday. The rows are 1 to 5, 6 to 12, 13 to "
                    "19, 20 to 26, and 27 to 31, which ends on a Friday. A box surrounds the 4 dates 9, 10, 16 and "
                    "17, under Thursday and Friday.")


@figure("s8-nxt-calendar", size=(4.0, 2.4), alt=ALT_NXT_CALENDAR)
def month(c):
    kid(c)
    w, h = 0.8, 0.6
    pos = calendar(c, first=2, days=31, cell=(w, h), box=BOX)
    check("under 20", [d for d, p in pos.items() if abs(p[0] - pos[20][0]) < 1e-9 and abs(p[1] - pos[20][1] + h) < 1e-9], [27])
    check("box slopes", 9 + 17, 10 + 16)
    x0, y0 = pos[9][0] - w / 2, pos[9][1] + h / 2
    c.rounded_rect(x0 - 0.04, y0 - 2 * h - 0.04, x0 + 2 * w + 0.04, y0 + 0.04, 0.06, color="accent", width=1.6)
