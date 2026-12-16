"""A4, Chapter 8, fig:modh-opening. Three modules side by side.

Left: the plane R^2 as a module over R, with v = (1, 0.5) and 2v. Middle: Z/6 as a module over Z, with an arrow
from each element k to 2k, the action of the scalar 2. Right: the plane as a module over R[x] for the rotation T
through a right angle, with v and x . v = Tv. The program computes 2k modulo 6 and Tv, and checks that T^2 v = -v.
"""

import math

from mhb.figlib import FULL, figure

V = (1.0, 0.5)
DOUBLE = {k: (2 * k) % 6 for k in range(6)}
assert DOUBLE == {0: 0, 1: 2, 2: 4, 3: 0, 4: 2, 5: 4}


def rot(v):
    return (-v[1], v[0])


TV = rot(V)
assert rot(TV) == (-V[0], -V[1])

ALT = ("Three panels. Left: axes in the plane, an arrow v and a longer arrow 2v in the same direction. Middle: six "
       "dots on a circle labelled 0 to 5, with arrows 1 to 2, 2 to 4, 3 to 0, 4 to 2 and 5 to 4, the action of 2 "
       "on Z/6. Right: axes, an arrow v and the arrow Tv, turned a right angle from v, with a curved arrow from v to "
       "Tv marked x.")


@figure("a4-modh-opening", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def opening(left, middle, right):
    left.axes(-0.3, 2.3, -0.3, 1.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    left.arrow((0, 0), (2 * V[0], 2 * V[1]), color="accent", label="2v", pos="above left")
    left.arrow((0, 0), V, color="ink", width=1.1, label="v", pos="below right")
    left.label((1.0, 2.0), r"\mathbb{R}^2 \text{ over } \mathbb{R}", pos="center", size="footnotesize")

    r = 0.9
    pos = {k: (r * math.cos(math.pi / 2 - k * math.pi / 3), r * math.sin(math.pi / 2 - k * math.pi / 3))
           for k in range(6)}
    middle.circle((0, 0), r, color="light", width=0.5)
    for k, p in pos.items():
        middle.point(p, color="ink", r=2.0)
        middle.label(p, str(k), pos=90 - 60 * k, size="footnotesize", gap=3.5)
    for k, t in DOUBLE.items():
        if k == t:
            continue
        p, q = pos[k], pos[t]
        a = 0.12
        d = (q[0] - p[0], q[1] - p[1])
        L = math.hypot(*d)
        o = 0.06 if DOUBLE.get(t) == k else 0.0       # move a pair of opposite arrows apart
        n = (-d[1] / L * o, d[0] / L * o)
        middle.arrow((p[0] + a * d[0] + n[0], p[1] + a * d[1] + n[1]),
                     (q[0] - a * d[0] + n[0], q[1] - a * d[1] + n[1]), color="accent", width=0.6)
    middle.label((0, 1.5), r"\mathbb{Z}/6 \text{ over } \mathbb{Z}", pos="center", size="footnotesize")

    right.axes(-1.0, 1.3, -0.3, 1.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    right.arrow((0, 0), V, color="ink", width=1.1, label="v", pos="below right")
    right.arrow((0, 0), TV, color="accent", label="Tv", pos="above left")
    a0 = math.degrees(math.atan2(V[1], V[0]))
    right.arc((0, 0), 0.6, a0 + 8, a0 + 82, color="muted", width=0.5, arrow="->")
    right.label((0.3, 0.62), "x", pos="above right", size="footnotesize", color="muted")
    right.label((0.15, 2.0), r"\mathbb{R}^2 \text{ over } \mathbb{R}[x]", pos="center", size="footnotesize")
