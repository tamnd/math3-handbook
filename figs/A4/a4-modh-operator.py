"""A4, Chapter 8, fig:modh-operator. The plane as a module over R[x] for the rotation through a right angle.

The rotation T(a, b) = (-b, a) acts as x. For v = (1, 0.4) the vectors v, Tv, T^2 v and T^3 v are drawn, with a curved
arrow from each to the next. The program checks that T^4 v = v and that (x^2 + 1) . v = T^2 v + v = 0.
"""

import math

from mhb.figlib import figure


def rot(v):
    return (-v[1], v[0])


V = (1.0, 0.4)
ORBIT = [V]
for _ in range(3):
    ORBIT.append(rot(ORBIT[-1]))
assert rot(ORBIT[3]) == V
assert all(abs(ORBIT[2][i] + V[i]) < 1e-12 for i in range(2))     # (x^2 + 1) . v = 0
NAMES = ["v", r"x \cdot v", r"x^2 \cdot v = -v", r"x^3 \cdot v"]
POS = ["right", "above", "left", "below"]

ALT = ("Axes in the plane and four arrows from the origin: v, pointing right and a little up, then x . v, then "
       "x^2 . v = -v, then x^3 . v, each turned a right angle from the one before. Curved arrows on a circle lead from "
       "the tip of each arrow to the tip of the next, and the fourth leads back to v.")


@figure("a4-modh-operator", size=(3.2, 2.6), alt=ALT)
def operator(c):
    c.axes(-1.45, 1.45, -1.3, 1.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    r = math.hypot(*V)
    c.circle((0, 0), r, color="light", width=0.5)
    for k, w in enumerate(ORBIT):
        c.arrow((0, 0), w, color="ink" if k == 0 else "accent", width=1.0 if k == 0 else 0.8)
        c.label(w, NAMES[k], pos=POS[k], size="footnotesize", gap=6)
        a0 = math.degrees(math.atan2(w[1], w[0]))
        c.arc((0, 0), r, a0 + 10, a0 + 80, color="muted", width=0.5, arrow="->")
