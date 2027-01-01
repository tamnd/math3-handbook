"""F12, Chapter 8, fig:ancl-char-triangle. The characteristic triangle and Leibniz's transmutation, in modern terms.
The curve is y = 0.5 + x - 0.2x^2, and P = (1.5, 1.55) lies on it with the slope y' = 0.4. The tangent at P meets
the y axis at (0, z) with z = y - x y' = 0.95. The point Q lies on the tangent a step dx = 0.8 to the left, and the
triangle QRP with legs dx, dy = y' dx and hypotenuse ds is the characteristic triangle (drawn large). The triangle
OQP has the area z dx / 2: its base is ds and its height is the distance p from O to the tangent, and the triangle
with legs p and z is similar to the characteristic triangle, so p ds = z dx. The program checks these facts."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def y(x):
    return 0.5 + x - 0.2 * x * x


def dy(x):
    return 1 - 0.4 * x


XP, DX = 1.5, 0.8
P = (XP, y(XP))
S = dy(XP)
Z = P[1] - XP * S
T = (0.0, Z)
Q = (XP - DX, P[1] - S * DX)
R = (XP - DX, P[1])
assert math.isclose(P[1], 1.55) and math.isclose(S, 0.4) and math.isclose(Z, 0.95)
# Q lies on the tangent, and the tangent passes through T.
assert math.isclose(Q[1], Z + S * Q[0]) and math.isclose(P[1], Z + S * P[0])
area = abs(Q[0] * P[1] - Q[1] * P[0]) / 2
assert math.isclose(area, Z * DX / 2)
# The foot N of the perpendicular from O to the tangent, and p ds = z dx.
t = -(T[0] * 1 + T[1] * S) / (1 + S * S)
N = (T[0] + t, T[1] + t * S)
assert math.isclose(N[0] * 1 + N[1] * S, 0.0, abs_tol=1e-12)
p = math.hypot(*N)
ds = math.hypot(DX, S * DX)
assert math.isclose(p * ds, Z * DX) and math.isclose(p, Z / math.sqrt(1 + S * S))
# The place of the name ds inside the triangle QRP: 0.1 below RP and 0.1 above the tangent.
DS = (1.0, 1.45)
assert math.isclose(P[1] - DS[1], 0.1) and math.isclose(DS[1] - (Z + S * DS[0]), 0.1)
# The curve lies below its tangent (y'' < 0), so the characteristic triangle QRP lies above it near P.
assert all(y(x) <= Z + S * x + 1e-12 for x in [k * 0.01 for k in range(0, 251)])

ALT = ("A curve rising to the right and bending down, with a point P on it. The tangent at P, a thin line, runs "
       "across the picture and meets the y axis at the point (0, z). A point Q lies on the tangent to the left of P. "
       "A small right triangle QRP has a vertical leg dy from Q up to R and a horizontal leg dx from R to P; its "
       "hypotenuse ds lies on the tangent. The triangle with corners at the origin O, Q and P is shaded. A dashed "
       "segment p runs from O to the tangent and meets it at a right angle, to the left of the y axis.")


@figure("f12-ancl-char-triangle", size=(3.5, 2.5), aspect="equal", alt=ALT)
def draw(c):
    c.region([(0.0, 0.0), Q, P], color="series2", k=0.8)
    c.axes(-0.6, 2.6, 0.0, 2.0, xticks=[], yticks=[], zero="")
    c.function(y, 0.0, 2.5, color="series1", width=style.CURVE)
    c.segment((-0.55, Z - 0.55 * S), (2.45, Z + 2.45 * S), color="muted", width=style.CONSTR)
    c.segment((0.0, 0.0), Q, color="series2", width=style.CONSTR)
    c.segment((0.0, 0.0), P, color="series2", width=style.CONSTR)
    c.polygon([Q, R, P], color="ink", width=style.VECTOR)
    c.segment((0.0, 0.0), N, color="ink", width=style.CTRL, dash="dashed")
    c.right_angle(N, (0.0, 0.0), P, s=4.5)
    c.point((0.0, 0.0), "O", pos="below left", r=1.3)
    c.point(T, "(0, z)", pos="above left", r=1.3, size="footnotesize")
    c.point(P, "P", pos="below right", r=1.3)
    c.point(Q, "Q", pos="below right", r=1.3)
    c.label(R, "R", pos="above left")
    c.label(((Q[0] + P[0]) / 2, P[1]), "dx", pos="above", size="footnotesize")
    c.label((Q[0], (Q[1] + P[1]) / 2), "dy", pos="left", size="footnotesize")
    c.label(DS, "ds", pos="center", size="scriptsize")
    c.label(((0.0 + N[0]) / 2, (0.0 + N[1]) / 2), "p", pos="left", size="footnotesize")
