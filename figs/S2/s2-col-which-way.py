"""S2, Chapter 6, fig:col-which-way. Three sums, three ways: (a) 300 - 298 by counting up on an open number line, one hop of 2; (b) 46 + 99 on an open number line, a hop of 100 and a hop back of 1; (c) 527 + 386 in columns, with two carries and the answer 913.

Method: open_line(), hop() and mark() of the kit in (a) and (b), at the same scale; columns() in (c). The code checks 298 + 2 = 300, 46 + 100 - 1 = 145 and 527 + 386 = 913.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns, hop, mark, open_line


ALT = ("Three panels. (a) Count up: a short line with a hop +2 from 298 to 300. (b) A nearby hundred: a line with "
       "marks 46, 145 and 146, a big hop +100 above it from 46 to 146, and a small hop −1 below it back to 145. (c) "
       "Columns: 527 plus 386 with carried 1s over the hundreds and the tens, and 913 under the line.")


@figure("s2-col-which-way", size=(FULL, 1.9), panels=3, ratios=(0.8, 1.2, 0.8), alt=ALT)
def which_way(a, b, c):
    for p in (a, b, c):
        kid(p)
    check("(a)", 298 + 2, 300)
    open_line(a, 0.0, 2.6)
    mark(a, 0.6, 0, "298")
    mark(a, 2.0, 0, "300")
    hop(a, 0.6, 2.0, label="+2", height=0.6)
    a.path([(0, -0.7), (2.6, 1.3)], color=None)
    a.caption = "count up"
    check("(b)", 46 + 100 - 1, 145)
    open_line(b, 0.0, 4.0)
    mark(b, 0.4, 0, "46")
    mark(b, 3.6, 0, "146")
    mark(b, 2.6, 0, "145")
    hop(b, 0.4, 3.6, label="+100", height=0.8)
    hop(b, 3.6, 2.6, y=-0.62, label="-1", height=0.4, below=True)
    b.path([(0, -1.3), (4.0, 1.3)], color=None)
    b.caption = "a nearby hundred"
    check("(c)", 527 + 386, 913)
    columns(c, ["527", "386"], "+", "913", carries={1: "1", 2: "1"}, size="large")
    c.caption = "columns"
