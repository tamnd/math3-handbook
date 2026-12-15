"""S19, Chapter 11, fig:atr-grid (04-atr-sums.md).

O = (0, 0), P = (6, 2), Q = (5, 5). The angle of OP with the x-axis is arctan(1/3); the angle POQ is arctan(1/2),
since OPQ has the right angle at P and PQ = OP / 2; OQ is on the line y = x, at 45 degrees.
"""
import math

from mhb.figlib import figure

O, P, Q = (0, 0), (6, 2), (5, 5)
dot = (O[0] - P[0]) * (Q[0] - P[0]) + (O[1] - P[1]) * (Q[1] - P[1])
assert dot == 0
assert abs(math.dist(P, Q) / math.dist(O, P) - 0.5) < 1e-12
assert abs(math.atan(1 / 3) + math.atan(1 / 2) - math.pi / 4) < 1e-12


@figure("s19-atr-grid", size=(3.2, 2.9), aspect="equal", alt="A square grid with the points O at the origin, P = (6, 2) and Q = (5, 5). The segment OP rises 1 for each 3 to the right. The triangle OPQ has a right angle at P, and PQ is half as long as OP. The segment OQ lies on the diagonal of the grid, at 45 degrees.")
def grid(c):
    c.grid(0, 6.5, 0, 5.5, step=1)
    c.segment(O, (6.5, 0), color="muted")
    c.polygon([O, P, Q], color="ink")
    c.segment(O, Q, color="accent")
    c.right_angle(P, O, Q)
    c.angle(O, (1, 0), P, label="a", r=40)
    c.angle(O, P, Q, label="b", r=30)
    c.point(O, "O", pos="below left")
    c.point(P, "P", pos="right")
    c.point(Q, "Q", pos="above")
