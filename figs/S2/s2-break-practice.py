"""S2, Chapter 5, fig:break-practice. Kim's work on three subtractions, for an exercise: (a) 74 - 38 = 44, (b) 61 - 25 = 36 with the 6 crossed out to 5 and the 1 to 11, (c) 245 - 163 = 182 with the 4 tens crossed out to 14 but the hundreds not changed.

Method: columns() of the kit three times, with Kim's digits as given; the code computes the true answers (36, 36, 82) and checks that (a) and (c) are wrong and (b) is right, as the solution says.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns

WORK = (("74", "38", "44", {}), ("61", "25", "36", {(0, 1): "5", (0, 0): "11"}), ("245", "163", "182", {(0, 1): "14"}))


ALT = ("Three subtractions in columns, side by side. (a) 74 minus 38, with 44 under the line. (b) 61 minus 25, with "
       "the 6 crossed out to 5 and the 1 crossed out to 11, and 36 under the line. (c) 245 minus 163, with the 4 "
       "crossed out to 14 and the 2 not changed, and 182 under the line.")


@figure("s2-break-practice", size=(FULL, 1.75), panels=3, alt=ALT)
def practice(a, b, c):
    right = []
    for p, (x, y, kim, crossed) in zip((a, b, c), WORK):
        kid(p)
        columns(p, [x, y], "-", kim, crossed=crossed, ncols=3)
        right.append(int(x) - int(y) == int(kim))
    check("right answers", right, [False, True, False])
