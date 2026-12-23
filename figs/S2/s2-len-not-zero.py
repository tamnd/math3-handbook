"""S2, Chapter 9, fig:len-not-zero. A crayon on a ruler that does not start at the 0: its end is at the 3 and its tip at the 8. Hops over the 5 spaces from 3 to 8 show that it is 5 centimetres long.

Method: ruler() of the kit from 0 to 10; pencil() of s2len for the crayon, short and in a light tint, from X(3) to X(8); hop() of the kit over each centimetre above it. The code checks 8 - 3 = 5 and the count of hops.
"""
from mhb.figlib import WIDE, figure, tint
from mhb.figlib.school import kid

from s2kit import check, hop, ruler
from s2len import pencil

A, B = 3, 8


ALT = ("A ruler from 0 to 10 with a short pencil on it; the pencil's end is at the 3 and its tip at the 8. Above "
       "the pencil, 5 small hops numbered 1 to 5 go from one centimetre to the next, from 3 to 8.")


@figure("s2-len-not-zero", size=(WIDE, 1.7), alt=ALT)
def not_zero(c):
    kid(c)
    X = ruler(c, 10, h=1.1, size="normalsize")
    check("length", B - A, 5)
    pencil(c, X(A), X(B), 1.15, h=0.5, fill=tint("accent", 0.35))
    n = 0
    for v in range(A, B):
        hop(c, X(v), X(v + 1), y=1.75, height=0.3, label=str(v - A + 1), size="footnotesize")
        n += 1
    check("hops", n, 5)
