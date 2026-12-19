"""S24, Chapter 10, fig:are-velocity (04-are-distance.md).

A velocity v(t) = 6 - 2t (metres per second) for 0 <= t <= 5. The triangle above the axis, from t = 0 to 3, has area
9: the object moves 9 m forward. The triangle below, from t = 3 to 5, has area 4 and counts as -4: it moves 4 m back.
The signed area is 9 - 4 = 5, the change in position, and the distance travelled is 9 + 4 = 13.
"""
from fractions import Fraction as F

from mhb.figlib import figure

v = lambda t: 6 - 2 * t
up = F(3 * 6, 2)
down = F(2 * 4, 2)
assert v(3) == 0 and v(5) == -4 and (up, down) == (9, 4) and up - down == 5 and up + down == 13

ALT = ("Axes with the time t from 0 to 5.5 seconds and the velocity v from -4 to 6. The line v = 6 - 2t falls from "
       "(0, 6) through (3, 0) to (5, -4). The triangle between the line and the t-axis from 0 to 3 is shaded and "
       "marked +9. The triangle below the axis from 3 to 5 is shaded grey and marked -4.")


@figure("s24-are-velocity", size=(3.0, 2.3), aspect="auto", alt=ALT)
def velocity(c):
    c.region([(0, 0), (0, 6), (3, 0)], edge="ink", width=0.5)
    c.region([(3, 0), (5, -4), (5, 0)], color="muted", edge="ink", width=0.5)
    c.axes(0, 5.6, -4.3, 6.4, xlabel="t", ylabel="v", xticks=[1, 2, 3, 4, 5], yticks=[-4, 2, 4, 6], over=0.3,
           xticklabels=["1", "2", "", "4", ""])
    # The line crosses the axis at 3 and the region edge falls from 5: set those labels to the clear side.
    c.label((3, 0), "3", pos="below left", size="footnotesize", gap=2.6)
    c.label((5, 0), "5", pos="below right", size="footnotesize", gap=2.6)
    c.function(v, 0, 5.3)
    c.label((1, 1.6), "+9", size="footnotesize")
    c.label((4.35, -1.1), "-4", size="footnotesize")
