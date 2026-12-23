"""S2, Chapter 9, fig:len-add. The bar model of two ribbons put end to end: a red ribbon of 245 cm and a blue ribbon of 130 cm, with the whole ? over a brace.

Method: bar() of the school kit with the parts in proportion and plain labels with the unit. The code checks the whole 375.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid

from s2kit import check

PARTS = (245, 130)
U = 0.022


ALT = ("One bar cut into two parts: a shaded part 245 cm on the left and a shorter part 130 cm on the right. A "
       "brace over the whole bar reads ? cm.")


@figure("s2-len-add", size=(WIDE, 1.2), alt=ALT)
def add(c):
    kid(c)
    check("whole", sum(PARTS), 375)
    bar(c, list(PARTS), [f"{p} cm" for p in PARTS], unit=U, total="? cm", math=False)
