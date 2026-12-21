"""S19, Chapter 9, fig:afm-lines (03-afm-tangent.md).

y = 3x and y = x/2 through the origin; theta1 = atan 3, theta2 = atan(1/2), theta1 - theta2 = 45 degrees.
"""
import math

from mhb.figlib import figure

t1, t2 = math.atan(3), math.atan(0.5)
assert abs(math.degrees(t1 - t2) - 45) < 1e-9


@figure("s19-afm-lines", size=(3.4, 3.0), aspect="equal", alt="Two lines through the origin: the steep line y = 3x and the flat line y = x/2. Arcs mark the angle theta 1 of the steep line with the x-axis, the angle theta 2 of the flat line, and the angle of 45 degrees between the two lines.")
def lines(c):
    c.axes(-1.2, 3.2, -1.2, 3.4, xticks=[1, 2, 3], yticks=[1, 2, 3], halo=True)
    c.function(lambda x: 3 * x, -0.4, 1.1, color="ink")
    c.function(lambda x: 0.5 * x, -1.1, 3.1, color="accent")
    c.label((1.05, 3.15), "y = 3x", pos="right", size="footnotesize")
    c.label((3.0, 1.5), "y = \\tfrac12 x", pos="above", color="accent", size="footnotesize")
    c.angle((0, 0), (1, 0), (1, 3), label="\\theta_1", r=26)
    c.angle((0, 0), (1, 0), (2, 1), label="\\theta_2", r=40, color="accent")
    c.angle((0, 0), (2, 1), (1, 3), label="45^\\circ", r=58, color="muted")
