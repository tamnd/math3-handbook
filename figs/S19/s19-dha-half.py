"""S19, Chapter 10, fig:dha-half (02-dha-half.md).

Unit circle, A = (-1, 0), P = (cos x, sin x) with x = 70 degrees, H = (cos x, 0).
Triangle AOP is isosceles, so the angle PAO is a/2; AH = 1 + cos a, PH = sin a,
so tan(a/2) = sin a / (1 + cos a).
"""
import math

from mhb.figlib import figure

a = math.radians(70)
O, A = (0.0, 0.0), (-1.0, 0.0)
P = (math.cos(a), math.sin(a))
H = (P[0], 0.0)
angle_A = math.atan2(P[1] - A[1], P[0] - A[0])
assert abs(angle_A - a / 2) < 1e-12
assert abs(math.tan(a / 2) - P[1] / (1 + P[0])) < 1e-12
assert abs(math.tan(a / 2) - (1 - P[0]) / P[1]) < 1e-12


@figure("s19-dha-half", size=(3.4, 2.4), aspect="equal", alt="The upper half of the unit circle with the centre O, the point A = (-1, 0) and the point P of the angle x. The segment OP makes the angle x with the x-axis, and the segment AP makes the angle x over 2. The foot H of P on the x-axis gives AH = 1 + cos x and PH = sin x.")
def half(c):
    c.axes(-1.25, 1.25, -0.25, 1.2, xticks=(), yticks=(), zero="")
    c.arc(O, 1, 0, 180, color="muted")
    c.polygon([A, O, P], color="ink")
    c.segment(P, H, dash="dashed", color="muted")
    c.segment(A, P, color="accent")
    c.right_angle(H, P, O, s=4)
    c.angle(O, (1, 0), P, label="x", r=14)
    c.angle(A, O, P, label="\\tfrac{x}{2}", r=34, color="accent")
    c.point(A, "A", pos="below left")
    c.point(O, "O", pos="above left")
    c.point(P, "P", pos="above right")
    c.point(H, "H", pos="below right")
    c.brace(H, A, "1 + \\cos x", size="footnotesize")
    c.label((H[0], 0.5 * P[1]), "\\sin x", pos="right", color="muted", size="footnotesize")
