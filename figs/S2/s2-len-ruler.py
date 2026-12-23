"""S2, Chapter 9, fig:len-ruler. A pencil on a ruler: its end is at the 0 and its tip at the 7, so it is 7 centimetres long.

Method: ruler() of the kit from 0 to 10 with the millimetre marks; pencil() of s2len on its top edge from X(0) to X(7); a dashed line from the tip down to the 7. The code checks the reading 7 - 0.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, ruler
from s2len import pencil

LEN = 7


ALT = ("A pencil lies on a ruler numbered 0 to 10. Its end is at the 0, and a dashed line goes down from its tip to "
       "the 7.")


@figure("s2-len-ruler", size=(WIDE, 1.3), alt=ALT)
def read(c):
    kid(c)
    X = ruler(c, 10, h=1.1, size="normalsize")
    check("length", LEN - 0, 7)
    pencil(c, X(0), X(LEN), 1.15, h=0.5)
    c.segment((X(LEN), 1.65), (X(LEN), 1.1), color="accent", width=0.8, dash="dashed")
