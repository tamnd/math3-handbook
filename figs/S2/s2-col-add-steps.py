"""S2, Chapter 6, fig:col-add-steps. 468 + 357 in columns, one place at a time: (a) the ones, 8 + 7 = 15: write 5 and carry 1; (b) the tens, 1 + 6 + 5 = 12: write 2 and carry 1; (c) the hundreds, 1 + 4 + 3 = 8. The place that is worked on is tinted.

Method: columns() of the kit with mark for the tinted place, hide for the places not done yet and carries for the carries made so far. The code checks the three places and the sum 825.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("468 plus 357 in columns, three times side by side, with one column tinted each time. (a) Ones tinted: a "
       "carried 1 over the tens and only 5 in the answer. (b) Tens tinted: carried 1s over the tens and the "
       "hundreds, and 25 in the answer. (c) Hundreds tinted: the full answer 825.")


@figure("s2-col-add-steps", size=(FULL * 0.85, 2.4), panels=3, alt=ALT)
def steps(a, b, c):
    for p in (a, b, c):
        kid(p)
    check("ones", 8 + 7, 15)
    check("tens", 1 + 6 + 5, 12)
    check("hundreds", 1 + 4 + 3, 8)
    check("sum", 468 + 357, 825)
    columns(a, ["468", "357"], "+", "825", mark=0, hide={1, 2}, carries={1: "1"})
    a.caption = "ones"
    columns(b, ["468", "357"], "+", "825", mark=1, hide={2}, carries={1: "1", 2: "1"})
    b.caption = "tens"
    columns(c, ["468", "357"], "+", "825", mark=2, carries={1: "1", 2: "1"})
    c.caption = "hundreds"
