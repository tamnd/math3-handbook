"""S2, Chapter 4, fig:carry-hundred-written. 254 + 172 in columns: no carry from the ones, a carried 1 over the hundreds, and the answer 426.

Method: columns() of the kit with carries. The code checks each place: 4 + 2 = 6 ones, 5 + 7 = 12 tens, so 2 tens and a carried hundred, and 1 + 2 + 1 = 4 hundreds.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("254 plus 172 written in columns, with a small carried 1 over the hundreds and the answer 426 under the "
       "line.")


@figure("s2-carry-hundred-written", size=(1.6, 2.2), alt=ALT)
def written(c):
    kid(c)
    check("ones", 4 + 2, 6)
    check("tens", 5 + 7, 12)
    check("hundreds", 1 + 2 + 1, 4)
    check("sum", 254 + 172, 426)
    columns(c, ["254", "172"], "+", "426", carries={2: "1"})
