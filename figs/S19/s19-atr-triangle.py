"""S19, Chapter 11, fig:atr-triangle (03-atr-rules.md).

Right triangle with hypotenuse 1 and the leg x = 0.6 opposite the angle theta = arcsin x;
the other leg is sqrt(1 - x^2) = 0.8, so cos(arcsin x) = sqrt(1 - x^2).
"""
import math

from mhb.figlib import figure

x = 0.6
t = math.asin(x)
O, F, P = (0.0, 0.0), (math.cos(t), 0.0), (math.cos(t), math.sin(t))
assert abs(math.hypot(*P) - 1) < 1e-12 and abs(F[0] - math.sqrt(1 - x * x)) < 1e-12 and abs(P[1] - x) < 1e-12


@figure("s19-atr-triangle", size=(3.0, 2.0), aspect="equal", alt="A right triangle with the hypotenuse 1 and the angle theta at the left corner. The leg opposite theta has the length x, and the leg next to theta has the length square root of 1 minus x squared.")
def triangle(c):
    c.polygon([O, F, P])
    c.right_angle(F, O, P)
    c.angle(O, F, P, label="\\theta", r=22)
    c.label(((O[0] + P[0]) / 2, (O[1] + P[1]) / 2), "1", pos="above left")
    c.label((F[0], P[1] / 2), "x", pos="right")
    c.label((F[0] / 2, 0), "\\sqrt{1 - x^2}", pos="below")
