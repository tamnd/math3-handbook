"""G27, Chapter 5, fig:indd-opening. Small neighbourhoods and their boundaries.

(a) A curve y = 0.5 sin(1.4 x) + 0.15 x for 0 <= x <= 4, a point x0 on it at the parameter 2, and the open arc
of the parameters in (1.5, 2.5) in the accent colour, with its two ends as hollow dots. (b) A shaded region of
the plane, a point x0 in it, and the open disc of radius 0.5 around x0 with its boundary circle. The program
checks that the arc ends lie on the curve, that the arc contains x0, and that the disc lies in the region.
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return 0.5 * math.sin(1.4 * t) + 0.15 * t


T0, T1, T2 = 2.0, 1.5, 2.5
CURVE = [(4.0 * k / 160, f(4.0 * k / 160)) for k in range(161)]
ARC = [(T1 + (T2 - T1) * k / 40, f(T1 + (T2 - T1) * k / 40)) for k in range(41)]
assert T1 < T0 < T2 and ARC[0] == (T1, f(T1)) and ARC[-1] == (T2, f(T2))

CX, CY, R = 1.6, 0.4, 0.5      # the disc in panel (b)
BLOB = [(CX + (1.35 + 0.15 * math.cos(3 * t)) * math.cos(t), CY + (0.9 + 0.1 * math.sin(2 * t)) * math.sin(t))
        for t in [2 * math.pi * k / 96 for k in range(96)]]
for k in range(96):
    t = 2 * math.pi * k / 96
    rx, ry = 1.35 + 0.15 * math.cos(3 * t), 0.9 + 0.1 * math.sin(2 * t)
    assert min(rx, ry) > R + 0.2

ALT = ("Two panels. On the left, a wavy curve with a marked point x; a short piece of the curve around x is "
       "highlighted, and its two ends are hollow dots, the boundary of the arc. On the right, a shaded region of "
       "the plane with a marked point x and a small disc around it, drawn with its boundary circle.")


@figure("g27-indd-opening", size=(FULL * 0.95, 1.6), panels=2, alt=ALT)
def plot(a, b):
    a.curve(CURVE, color="ink", width=1.0)
    a.curve(ARC, color="accent", width=2.2)
    a.point((T0, f(T0)), r"x", pos="above right", color="ink")
    a.point((T1, f(T1)), color="accent", hollow=True, r=2.2)
    a.point((T2, f(T2)), color="accent", hollow=True, r=2.2)
    a.label((T2, f(T2)), r"\partial U", pos="below left", size="footnotesize", color="accent")
    a.view(-0.2, 4.2, -0.6, 1.3)

    b.region(BLOB, color="light", edge="muted")
    b.circle((CX, CY), R, color="accent", width=1.2)
    b.region([(CX + R * math.cos(t), CY + R * math.sin(t)) for t in [2 * math.pi * k / 72 for k in range(72)]],
             color="accent")
    b.point((CX, CY), r"x", pos="below left", color="ink")
    b.label((CX + R * 0.72, CY + R * 0.72), r"\partial U", pos="above right", size="footnotesize", color="accent")
    b.view(-0.1, 3.3, -0.6, 1.4)
