"""S2, Chapter 5, fig:break-pitfall. (a) Ben's work: 52 - 17 = 45, where he took 2 from 7 in the ones column. (b) The check: 45 + 17 = 62, not 52, so 45 is wrong.

Method: columns() of the kit twice; the code computes Ben's digits (|2 - 7| = 5 ones, 5 - 1 = 4 tens) and the sum 45 + 17 with its carry, and checks that it is not 52.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("(a) Ben's answer: 52 minus 17 in columns, with 45 under the line. (b) Add back: 45 plus 17 in columns, with "
       "a small carried 1 over the tens and 62 under the line.")


@figure("s2-break-pitfall", size=(WIDE, 1.6), panels=2, alt=ALT)
def pitfall(a, b):
    kid(a)
    kid(b)
    ben = 10 * (5 - 1) + abs(2 - 7)
    check("Ben's answer", ben, 45)
    columns(a, ["52", "17"], "-", str(ben))
    a.caption = "Ben's answer"
    back = ben + 17
    check("added back", back, 62)
    assert back != 52
    columns(b, [str(ben), "17"], "+", str(back), carries={1: "1"})
    b.caption = "add back"
