"""S24, Chapter 7, fig:plr-opening (index.md).

The groove of a record as an Archimedean spiral r = theta / (2 pi), drawn with five turns, from r = 1.5 to r = 6.5. The
point P is at the distance r from O, on the ray at the angle theta from the polar axis. On the dashed ray at -pi/4 the
turns cross at the distances 1.875, 2.875, ..., one apart.
"""
import math

from mhb.figlib import figure

T0, T1 = 3 * math.pi, 13 * math.pi


def R(t):
    return t / (2 * math.pi)


def pt(t):
    return (R(t) * math.cos(t), R(t) * math.sin(t))


TP = 10 * math.pi + math.pi / 3
P = pt(TP)
RAY = -math.pi / 4
CROSS = [pt(RAY + 2 * math.pi * k) for k in range(2, 7)]
assert all(abs(math.dist(CROSS[i], CROSS[i + 1]) - 1) < 1e-9 for i in range(4))

ALT = ("A spiral of five turns about a centre O, growing from the distance 1.5 to 6.5. A segment from O to a point P "
       "of the spiral in the upper right is labelled r, and the angle theta between the polar axis, drawn to the "
       "right, and the segment OP is marked. A dashed ray from O to the lower right meets the turns at five equally "
       "spaced points.")


@figure("s24-plr-opening", size=(3.0, 3.0), aspect="equal", alt=ALT)
def opening(c):
    n = 900
    c.curve([pt(T0 + (T1 - T0) * i / n) for i in range(n + 1)])
    c.segment((0, 0), (9.0, 0), color="ink")   # long enough that its name lies past the last turn
    c.label((9.0, 0), r"\text{polar axis}", pos="below left", size="footnotesize")
    c.helper((0, 0), (7.0 * math.cos(RAY), 7.0 * math.sin(RAY)))
    for q in CROSS:
        c.point(q, r=1.4)
    c.segment((0, 0), P, color="ink", width=1.0)
    c.angle((0, 0), (1, 0), P, label=r"\theta", r=14)
    c.label((P[0] / 2, P[1] / 2), "r", pos="above left")
    c.point((0, 0), "O", pos="below left")
    c.point(P, color="accent")
    c.label(P, "P", pos=60, gap=2.0, color="accent")   # outward along OP, close in, between two turns
