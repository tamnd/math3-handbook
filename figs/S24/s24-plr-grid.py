"""S24, Chapter 7, fig:plr-grid (01-plr-coordinates.md).

A polar grid: circles of radius 1 to 5 about O and rays at the multiples of pi/6. A = (4, 2 pi/3) in polar coordinates,
which is (-2, 2 sqrt 3); B = (-3, 4), with r = 5 and theta = 2.21; C = (0, -2), with r = 2 and theta = -pi/2.
"""
import math

from mhb.figlib import figure

A = (4 * math.cos(2 * math.pi / 3), 4 * math.sin(2 * math.pi / 3))
B = (-3.0, 4.0)
C = (0.0, -2.0)
assert abs(math.hypot(*B) - 5) < 1e-12 and abs(math.atan2(B[1], B[0]) - 2.214) < 1e-3
assert abs(A[0] + 2) < 1e-12

ALT = ("A polar grid of five circles about the pole O and twelve rays from O at the multiples of pi/6, with the polar "
       "axis drawn to the right. The point A lies on the fourth circle, on the ray at 2 pi/3 in the upper left. The "
       "point B lies on the fifth circle, a little further to the left. The point C lies on the second circle, "
       "straight below O.")


@figure("s24-plr-grid", size=(3.0, 3.0), aspect="equal", alt=ALT)
def grid(c):
    for k in range(1, 6):
        c.circle((0, 0), k, color="light" if k < 5 else "muted", width=0.5)
    for j in range(12):
        a = j * math.pi / 6
        c.segment((0, 0), (5 * math.cos(a), 5 * math.sin(a)), color="light", width=0.5)
    c.arrow((0, 0), (5.7, 0), color="ink", width=0.6)
    for k in range(1, 6):
        c.label((k, 0), str(k), pos="below right", size="scriptsize", gap=1.2)
    c.label((5 * math.cos(math.pi / 6), 5 * math.sin(math.pi / 6)), r"\frac{\pi}{6}", pos="above right",
            size="footnotesize")
    c.label((5 * math.cos(math.pi / 2), 5), r"\frac{\pi}{2}", pos="above", size="footnotesize")
    c.segment((0, 0), A, color="accent", width=1.0)
    c.segment((0, 0), B, color="accent", width=1.0)
    c.segment((0, 0), C, color="accent", width=1.0)
    c.point((0, 0), "O", pos="below left")
    c.point(A, "A", pos="right", color="accent")
    c.point(B, "B", pos="above left", color="accent")
    c.point(C, "C", pos="below left", color="accent")
