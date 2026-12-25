"""N9, Chapter 6, fig:pwv-kirchhoff. The sphere of the radius 5 around a point at the distance 5 from the unit ball.

A cut through x and the center. The circle with the center x meets the unit circle where cos(theta) = 0.98. The program
checks this, the share (1 - 0.98)/2 = 0.01 of the sphere and the value u = 5 * 0.01 = 0.05 of eq:pwv-sound.
"""

import math

from mhb.figlib import WIDE, figure

D, T = 5.0, 5.0
KAPPA = (D * D + T * T - 1) / (2 * D * T)
TH = math.acos(KAPPA)
assert abs(KAPPA - 0.98) < 1e-12 and abs(T * (1 - KAPPA) / 2 - 0.05) < 1e-12
assert abs(T * (1 - KAPPA) / 2 - (1 - (D - T) ** 2) / (4 * D)) < 1e-12


def on(a):
    return (D - T * math.cos(a), T * math.sin(a))


assert abs(math.hypot(*on(TH)) - 1) < 1e-12

ALT = ("A shaded circle of the radius 1 with its center 0 on the left, and a point x at the distance 5 on the right. A "
       "large arc with the center x passes through 0. The piece of the arc inside the small circle is thick. Two lines "
       "join x with the ends of this piece, and the angle theta at x is marked.")


@figure("n9-pwv-kirchhoff", size=(WIDE * 0.95, 1.95), aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.25, 5.6, -1.65, 1.65)
    c.circle((0, 0), 1, color="muted", width=0.8, fill="muted!12")
    big = 0.33
    c.path([on(-big + 2 * big * i / 80) for i in range(81)], color="series1", width=0.8)
    c.path([on(-TH + 2 * TH * i / 40) for i in range(41)], color="series1", width=2.4)
    for s in (1, -1):
        c.segment((D, 0), on(s * TH), color="muted", width=0.6)
    c.segment((D, 0), (0, 0), color="muted", width=0.6, dash="dashed")
    c.path([(D - 2.1 * math.cos(TH * i / 20), 2.1 * math.sin(TH * i / 20)) for i in range(21)], color="ink", width=0.7)
    c.label((D - 2.1 * math.cos(TH / 2), 2.1 * math.sin(TH / 2)), r"\theta", pos="left", size="footnotesize", gap=2)
    c.point((0, 0), color="ink")
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=3)
    c.point((D, 0), color="ink")
    c.label((D, 0), "x", pos="right", size="footnotesize", gap=3)
    c.label(on(big), r"\partial B(x, 5)", pos="right", size="footnotesize", gap=3)
    c.label((-math.cos(1.0), -math.sin(1.0)), "B(0, 1)", pos="below", size="footnotesize", gap=4)
