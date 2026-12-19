"""S24, Chapter 6, fig:pmc-projectile (05-pmc-speed.md).

A ball thrown at 20 m/s from the ground at the angles 30, 45, 60 and 75 degrees, with g = 9.8 m/s^2:
x = 20 cos(a) t, y = 20 sin(a) t - 4.9 t^2. The ranges are 400 sin(2a)/9.8: 35.3, 40.8, 35.3 and 20.4 metres; the
angles 30 and 60 degrees land at the same point, and 45 degrees goes furthest.
"""
import math

from mhb.figlib import WIDE, figure

V, G = 20.0, 9.8
ANG = (30, 45, 60, 75)


def rng(a):
    return V * V * math.sin(math.radians(2 * a)) / G


assert abs(rng(30) - rng(60)) < 1e-9 and max(ANG, key=rng) == 45
assert abs(rng(45) - 40.816) < 1e-3

ALT = ("Axes with x from 0 to 42 metres and y from 0 to 20 metres. Four arches start at the origin. The 30 degree arch "
       "is low and lands at 35.3. The 45 degree arch lands furthest, at 40.8. The 60 degree arch is higher and lands at "
       "35.3, the same point as the 30 degree arch. The 75 degree arch is the highest, about 19 metres, and lands at "
       "20.4.")


@figure("s24-pmc-projectile", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def proj(c):
    c.axes(0, 43, 0, 21, xticks=[10, 20, 30, 40], yticks=[5, 10, 15, 20], xlabel="x \\text{ (m)}",
           ylabel="y \\text{ (m)}", over=2)
    for a in ANG:
        ar = math.radians(a)
        tf = 2 * V * math.sin(ar) / G
        pts = [(V * math.cos(ar) * s, V * math.sin(ar) * s - G * s * s / 2) for s in
               [tf * i / 100 for i in range(101)]]
        c.curve(pts, color="accent" if a == 45 else "ink", width=1.6 if a == 45 else 1.0)
        top = pts[50]
        # The 75 degree path falls through the top of the 30 degree path: set that label to the left.
        c.label(top, f"{a}^\\circ", pos="above left" if a == 30 else "above", size="footnotesize")
