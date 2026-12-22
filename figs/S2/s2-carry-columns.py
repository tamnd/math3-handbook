"""S2, Chapter 4, fig:carry-columns. 243 + 152 written in columns, with h, t and o over the hundreds, the tens and the ones, and the answer 395.

Method: columns() of the kit with heads=True. The code checks each place: 3 + 2 = 5, 4 + 5 = 9, 2 + 1 = 3, and that no place is more than 9.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("243 plus 152 written in columns, with the letters h, t and o over the three columns, and the answer 395 "
       "under the line.")


@figure("s2-carry-columns", size=(1.6, 2.4), alt=ALT)
def written(c):
    kid(c)
    for name, got, want in (("ones", 3 + 2, 5), ("tens", 4 + 5, 9), ("hundreds", 2 + 1, 3)):
        check(name, got, want)
        check(name + " is a digit", got <= 9, True)
    check("sum", 243 + 152, 395)
    columns(c, ["243", "152"], "+", "395", heads=True)
