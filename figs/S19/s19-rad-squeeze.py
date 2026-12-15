"""S19, Chapter 6, fig:rad-squeeze (04-rad-small.md).

For 0 < x < pi/2: the triangle OAP lies inside the sector OAP, which lies inside the triangle OAT, where A = (1, 0),
P = (cos x, sin x) and T = (1, tan x). The areas are sin(x)/2 < x/2 < tan(x)/2. Drawn with x = 0.75.
"""
import math

from mhb.figlib import figure

x = 0.75
O, A = (0.0, 0.0), (1.0, 0.0)
Pp = (math.cos(x), math.sin(x))
T = (1.0, math.tan(x))
a1, a2, a3 = math.sin(x) / 2, x / 2, math.tan(x) / 2
assert a1 < a2 < a3
# T lies on the ray OP
assert abs(T[1] * Pp[0] - T[0] * Pp[1]) < 1e-12
arc = [(math.cos(x * i / 40), math.sin(x * i / 40)) for i in range(41)]


@figure("s19-rad-squeeze", size=(5.2, 1.9), panels=3, alt="Three panels with the same picture: the quarter of the unit circle, the point A = (1, 0), the point P on the circle at the angle x, and the point T where the ray OP meets the vertical line through A. Left: the triangle OAP is shaded. Middle: the sector OAP is shaded. Right: the triangle OAT is shaded. Each shaded shape contains the one before it.")
def squeeze(a, b, c):
    for k, reg, name in ((a, [O, A, Pp], "\\tfrac12\\sin x"), (b, [O] + arc, "\\tfrac12 x"), (c, [O, A, T], "\\tfrac12\\tan x")):
        k.arc(O, 1.0, 0, 90, color="muted")
        k.segment(O, (1.15, 0), color="ink")
        k.segment(O, (0, 1.05), color="ink")
        k.segment(A, (1, 1.0), color="muted", dash="dotted")
        k.segment(O, T, color="ink")
        k.region(reg, color="accent")
        k.polygon(reg, color="accent")
        k.point(O, "O", pos="below left")
        k.point(A, "A", pos="below")
        k.point(Pp, "P", pos="above left")
        k.point(T, "T", pos="right")
        k.angle(O, A, Pp, r=10)
        k.label((0.2, 0.07), "x", size="scriptsize")
        k.label((0.55, -0.32), name, size="footnotesize", color="accent")
