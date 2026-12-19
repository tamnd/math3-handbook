"""S19, Chapter 5, fig:uci-incline (04-uci-coordinates.md).

Two lines and their angles of inclination: y = x/2 + 1 with the slope 1/2 and alpha about 26.6 degrees, and y = -x + 3
with the slope -1 and alpha = 135 degrees.
"""
import math

from mhb.figlib import figure

a1 = math.degrees(math.atan(0.5))
a2 = 180 + math.degrees(math.atan(-1))
assert abs(a1 - 26.565) < 1e-3 and abs(a2 - 135) < 1e-9
assert abs(math.tan(math.radians(a2)) + 1) < 1e-9


@figure("s19-uci-incline", size=(4.2, 2.4), alt="Axes with two lines. The line y = x/2 + 1 crosses the x-axis at -2 and climbs gently; the angle from the positive x-direction to the line is alpha, about 26.6 degrees. The line y = -x + 3 crosses the x-axis at 3 and falls; its angle of inclination is 135 degrees, an obtuse angle measured counterclockwise from the positive x-direction.")
def incline(a):
    a.axes(-3.5, 4.5, -0.5, 3.5, xticks=[-2, 3], yticks=())
    a.function(lambda x: x / 2 + 1, -3.4, 4.4, color="accent")
    a.function(lambda x: -x + 3, -0.4, 4.0, color="ink", width=1.0)
    a.angle((-2, 0), (0, 0), (0, 1), r=18, color="accent")
    a.label((-1.3, 0.2), "\\alpha", size="footnotesize", color="accent")
    a.angle((3, 0), (4, 0), (2, 1), r=12, color="ink")
    a.label((3.35, 0.5), "135^\\circ", size="footnotesize")
    a.label((4.1, 3.35), "y = \\frac{x}{2} + 1", pos="left", size="footnotesize", color="accent")
    a.label((0.3, 2.9), "y = -x + 3", pos="right", size="footnotesize")
