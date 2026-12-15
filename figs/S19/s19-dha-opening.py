"""S19, Chapter 10, fig:dha-opening (index.md).

Isosceles triangle OAB with OA = OB = 1 and the angle 2a at O, a = 35 degrees. M is the midpoint of AB,
so OM = cos a and AM = MB = sin a; F is the foot of the height from B, so BF = sin 2a.
The area is (1/2) * OA * BF = (1/2) sin 2a, and also AM * OM = sin a cos a.
"""
import math

from mhb.figlib import figure

a = math.radians(35)
O, A = (0.0, 0.0), (1.0, 0.0)
B = (math.cos(2 * a), math.sin(2 * a))
M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
F = (B[0], 0.0)
d = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
assert abs(d(O, M) - math.cos(a)) < 1e-12 and abs(d(A, M) - math.sin(a)) < 1e-12
assert abs(d(B, F) - math.sin(2 * a)) < 1e-12
assert abs(0.5 * 1 * d(B, F) - d(A, M) * d(O, M)) < 1e-12


@figure("s19-dha-opening", size=(3.4, 2.9), aspect="equal", alt="An isosceles triangle OAB with two sides of length 1 and the angle 2a at O, drawn in a quarter of the unit circle. The line OM to the midpoint M of AB halves the angle and is perpendicular to AB. OM has the length cos a and AM has the length sin a. A dashed segment from B down to OA is the height sin 2a.")
def opening(c):
    c.arc(O, 1, -5, 95, color="muted")
    c.polygon([O, A, B])
    c.segment(O, M, color="accent")
    c.segment(B, F, dash="dashed", color="muted")
    c.right_angle(M, O, A)
    c.right_angle(F, A, B, s=4)
    c.angle(O, A, M, label="a", r=26)
    c.angle(O, M, B, label="a", r=34)
    c.point(O, "O", pos="below left")
    c.point(A, "A", pos="below right")
    c.point(B, "B", pos="above")
    c.point(M, "M", pos="above right")
    c.label((0.7 * M[0], 0.7 * M[1]), "\\cos a", pos="below right", color="accent", size="footnotesize")
    c.label(((A[0] + M[0]) / 2, (A[1] + M[1]) / 2), "\\sin a", pos="right", size="footnotesize")
    c.label((F[0], 0.45 * B[1]), "\\sin 2a", pos="left", color="muted", size="footnotesize")
