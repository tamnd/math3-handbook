"""D13, Chapter 12, fig:har-cone. The cone over the arrangement of the two points -1 and 1 of R. The points sit on the
dashed line x_2 = 1 of R^2 as (-1, 1) and (1, 1). The cone has the lines x_1 + x_2 = 0 and x_1 - x_2 = 0 through
these points and 0, and the line H_0 = {x_2 = 0}. Checked below: the cone over the hyperplane x = b of R is the line
x_1 - b x_2 = 0, it meets the line x_2 = 1 in the point (b, 1), and the three lines of the cone pass through 0. The
characteristic polynomial (t - 1)(t - 2) of the cone is (t - 1) times the polynomial t - 2 of the two points."""

from mhb.figlib import figure

POINTS = [-1, 1]


def cone_line(b):
    """The line x_1 - b x_2 = 0 as (u, v) with u x_1 + v x_2 = 0."""
    return (1, -b)


LINES = [cone_line(b) for b in POINTS]
for b, (u, v) in zip(POINTS, LINES):
    assert u * b + v * 1 == 0          # the point (b, 1) is on the cone line
assert LINES == [(1, 1), (1, -1)]      # x_1 + x_2 = 0 and x_1 - x_2 = 0
# three lines through 0 in the plane: chi = t^2 - 3t + 2 = (t - 1)(t - 2)
for t in range(-3, 6):
    assert t ** 2 - 3 * t + 2 == (t - 1) * (t - 2)

X0, X1, Y0, Y1 = -1.8, 1.8, -1.3, 1.6

ALT = ("Two crossing lines through the origin of the plane, x_1 + x_2 = 0 falling to the right and x_1 - x_2 = 0 "
       "rising to the right, and the horizontal line H_0 through the origin. A dashed horizontal line x_2 = 1 meets "
       "the two crossing lines in the points -1 and 1. The origin is marked 0.")


@figure("d13-har-cone", size=(3.2, 1.9), aspect="equal", alt=ALT)
def cone(c):
    c.segment((X0, 1.0), (X1, 1.0), color="ink", width=0.8, dash="dashed")
    c.label((X1, 1.0), "x_2 = 1", pos="right", size="footnotesize")
    c.segment((X0, 0.0), (X1, 0.0), color="accent", width=1.1)
    c.label((X1, 0.0), "H_0", pos="right", size="footnotesize")
    c.segment((Y0, Y0), (Y1, Y1), color="accent", width=1.1)
    c.label((Y1, Y1), "x_1 - x_2 = 0", pos="right", size="footnotesize")
    c.segment((-Y0, Y0), (-Y1, Y1), color="accent", width=1.1)
    c.label((-Y1, Y1), "x_1 + x_2 = 0", pos="left", size="footnotesize")
    c.point((-1.0, 1.0), label="-1", pos=67.5, r=1.6)
    c.point((1.0, 1.0), label="1", pos=112.5, r=1.6)
    c.point((0.0, 0.0), label="0", pos=270, r=1.3)
