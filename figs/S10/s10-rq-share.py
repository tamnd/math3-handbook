"""S10, Chapter 9, fig:rq-share. Two meanings of -3/4 on the number line. Top: three steps of -1/4 from 0, the
opposite of 3/4. Bottom: -3 cut into 4 equal parts, so (-3) / 4; each part is -3/4. Both end at the same point."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 1.25
Y2 = -1.35


@figure("s10-rq-share", size=(FULL, 2.9), alt="Two number lines from -3 to 1 in quarters. On the top line, three dashed arrows of minus one quarter each go from 0 to minus three quarters. On the bottom line, four dashed arrows of minus three quarters each go from 0 to -3, and the first arrow ends at minus three quarters.")
def share(c):
    X = signed_line(c, -3, 1, unit=U, step=Fraction(1, 4), every=4)
    v = Fraction(0)
    for _ in range(3):
        v = move(c, X, v, Fraction(-1, 4), rise=0.35, label=r"-\tfrac{1}{4}")
    assert v == Fraction(-3, 4)
    dot(c, X, v)
    c.text((X(-3) - 0.3, 0.55), "three times one quarter, to the left", pos="right", size="footnotesize")
    X2 = signed_line(c, -3, 1, unit=U, y=Y2, step=Fraction(1, 4), every=4)
    w = Fraction(0)
    for _ in range(4):
        w = move(c, X2, w, Fraction(-3, 4), y=Y2, rise=0.4, label=r"-\tfrac{3}{4}")
    assert w == -3 and Fraction(-3, 4) * 4 == -3
    dot(c, X2, Fraction(-3, 4), y=Y2)
    dot(c, X2, -3, y=Y2)
    c.text((X(-3) - 0.3, Y2 - 0.5), r"$-3$ cut into 4 equal parts", pos="right", size="footnotesize")
