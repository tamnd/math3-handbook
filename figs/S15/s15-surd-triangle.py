"""S15, Chapter 2, fig:surd-triangle.

A right triangle with the short sides sqrt(9) = 3 and sqrt(16) = 4 and the long side sqrt(25) = 5. The path along the
short sides (3 + 4 = 7) is longer than the long side (5).
"""
import math

from mhb.figlib import figure, style

a, b = 9, 16
assert math.sqrt(a) + math.sqrt(b) == 7 > 5 == math.sqrt(a + b)
P, Q, R = (0, 0), (4, 0), (4, 3)


@figure("s15-surd-triangle", size=(3.2, 2.0), alt="A right triangle with the right angle at the lower right. The bottom side has length root b = 4, the right side root a = 3, and the slanted side root of a plus b = 5. The two short sides are drawn in the accent colour.")
def triangle(c):
    c.region([P, Q, R], color="accent", k=0.9)
    c.segment(P, R, color="ink", width=style.VECTOR)
    c.segment(P, Q, color="accent", width=style.CURVE)
    c.segment(Q, R, color="accent", width=style.CURVE)
    s = 0.3
    c.path([(4 - s, 0), (4 - s, s), (4, s)], color="ink", width=style.CONSTR)
    c.label((2, 0), r"\sqrt{b} = 4", pos="below", color="accent", size="footnotesize")
    c.label((4, 1.5), r"\sqrt{a} = 3", pos="right", color="accent", size="footnotesize")
    c.label((2, 1.5), r"\sqrt{a + b} = 5", pos="above left", size="footnotesize")
