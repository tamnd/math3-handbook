"""S24, Chapter 3, fig:ieq-semicircle (04-ieq-am-gm.md).

Euclid's picture of the two means, for a = 4 and b = 1. A semicircle on a diameter of length a + b = 5. The
perpendicular at the point that splits the diameter into a and b has the height sqrt(ab) = 2, the geometric mean. The
radius has the length (a + b)/2 = 2.5, the average. A half-chord is never longer than the radius.
"""
import math

from mhb.figlib import WIDE, figure

a, b = 4.0, 1.0
r = (a + b) / 2
h = math.sqrt(r * r - (a - r) ** 2)
assert abs(h - math.sqrt(a * b)) < 1e-12 and h <= r

ALT = ("A semicircle on a horizontal diameter from A to B of length 5. The point P on the diameter splits it into a "
       "piece of length a = 4 on the left and b = 1 on the right. From P a vertical segment of length sqrt(ab) = 2 "
       "rises to the point C on the arc; the triangle ACB has a right angle at C. From the centre O a vertical radius "
       "of length (a + b)/2 = 2.5 rises to the top of the arc.")


@figure("s24-ieq-semicircle", size=(WIDE, 2.5), aspect="equal", alt=ALT)
def semicircle(c):
    O, A, B, P = (r, 0), (0, 0), (a + b, 0), (a, 0)
    C = (a, h)
    c.arc(O, r, 0, 180, color="ink")
    c.segment(A, B, color="ink")
    c.segment(P, C, color="accent", width=1.6)
    c.segment(O, (r, r), color="ink", dash="dashed")
    c.segment(A, C, color="muted")
    c.segment(C, B, color="muted")
    c.right_angle(P, C, A)
    c.right_angle(C, A, B)
    for p, t, pos in ((A, "A", "left"), (B, "B", "right"), (P, "P", "below"), (O, "O", "below"), (C, "C", "above right")):
        c.point(p, color="ink")
        c.label(p, t, pos=pos, size="footnotesize")
    c.label((a, h / 2), r"\sqrt{ab}", pos="right", color="accent", size="footnotesize")
    c.label((r, r * 0.6), r"\tfrac{a + b}{2}", pos="left", size="footnotesize")
    c.brace((a, -0.35), (0, -0.35), r"a", size="footnotesize")
    c.brace((a + b, -0.35), (a, -0.35), r"b", size="footnotesize")
