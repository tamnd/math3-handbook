"""S19, Chapter 9, fig:afm-rectangle (02-afm-sum.md).

a = 35 degrees, b = 25 degrees. O = (0, 0), P = cos b (cos a, sin a), Q = (cos(a + b), sin(a + b)), R = foot of P.
The height of Q is sin a cos b + cos a sin b.
"""
import math

from mhb.figlib import figure

a_, b_ = math.radians(35), math.radians(25)
O = (0.0, 0.0)
P = (math.cos(b_) * math.cos(a_), math.cos(b_) * math.sin(a_))
Q = (math.cos(a_ + b_), math.sin(a_ + b_))
R = (P[0], 0.0)
assert abs(math.dist(O, Q) - 1) < 1e-12 and abs(math.dist(P, Q) - math.sin(b_)) < 1e-12
assert abs((P[0] * (Q[0] - P[0]) + P[1] * (Q[1] - P[1]))) < 1e-12
assert abs(Q[1] - (math.sin(a_) * math.cos(b_) + math.cos(a_) * math.sin(b_))) < 1e-12


@figure("s19-afm-rectangle", size=(3.8, 2.9), aspect="equal", alt="A right triangle OPQ with the hypotenuse OQ of length 1 and the angle b at O, on top of a right triangle ORP with the angle a at O and R on the x-axis. At the right, two braces split the height of Q, which is sin(a + b), at the height of P: sin a cos b below and cos a sin b above.")
def rect(c):
    c.segment((-0.05, 0), (1.05, 0), color="muted")
    c.polygon([O, R, P], color="ink")
    c.polygon([O, P, Q], color="accent")
    c.right_angle(R, O, P)
    c.right_angle(P, O, Q)
    X = P[0] + 0.12
    c.segment(Q, (X, Q[1]), color="muted", dash="dotted")
    c.segment(P, (X, P[1]), color="muted", dash="dotted")
    c.brace((X, P[1]), (X, 0), "\\sin a\\cos b", size="footnotesize")
    c.brace((X, Q[1]), (X, P[1]), "\\cos a\\sin b", size="footnotesize")
    c.angle(O, R, P, label="a", r=20)
    c.angle(O, P, Q, label="b", r=28)
    for p, n, pos in ((O, "O", "below left"), (P, "P", "right"), (Q, "Q", "above"), (R, "R", "below")):
        c.point(p, n, pos=pos)
    c.label(((O[0] + Q[0]) / 2, (O[1] + Q[1]) / 2), "1", pos="above left", size="footnotesize")
