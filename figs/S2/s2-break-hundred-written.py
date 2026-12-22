"""S2, Chapter 5, fig:break-hundred-written. 325 - 172 in columns: the 3 hundreds crossed out to 2, the 2 tens crossed out to 12, and the answer 153.

Method: columns() of the kit with crossed digits; the code checks each column: 5 - 2 = 3, 12 - 7 = 5, 2 - 1 = 1.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("325 minus 172 written in columns, with the answer 153. The 3 in the hundreds is crossed out with a small 2 "
       "above it, and the 2 in the tens is crossed out with a small 12 above it.")


@figure("s2-break-hundred-written", size=(HALF, 1.6), alt=ALT)
def written(c):
    kid(c)
    check("ones", 5 - 2, 3)
    check("tens", 12 - 7, 5)
    check("hundreds", 2 - 1, 1)
    check("answer", 325 - 172, 153)
    columns(c, ["325", "172"], "-", "153", crossed={(0, 2): "2", (0, 1): "12"})
