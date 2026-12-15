"""S13, Chapter 6, fig:smp-digits. A table of random three-digit numbers. Read along the rows, and keep each
number from 001 to 600 that has not come before, until there are 10: these are the pupils of the sample."""

from mhb.figlib import FULL, figure
from _s13 import table
from smp_data import DIGITS, chosen


@figure("s13-smp-digits", size=(FULL, 1.3), alt="A table of 3 rows of 8 three-digit numbers. Ten cells are shaded: 482, 056, 260 and 391 in the first row, 004, 127, 573 and 238 in the second, and 341 and 519 in the third. The second 482, the number 000 and the numbers above 600 are not shaded.")
def digits(c):
    picked, cells = chosen(DIGITS)
    assert picked == [482, 56, 260, 391, 4, 127, 573, 238, 341, 519]
    table(c, DIGITS, at=(0.45, 1.2), cw=0.55, rh=0.36, head=False, shade=set(cells))
