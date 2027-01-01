"""G25, Chapter 7, fig:shlt-rods. The hyperboloid x^2 + y^2 = z^2 + 1 made of the rods of its two families.

The rod of the first family through the point (c, s, 0) of the unit circle is (c - t s, s + t c, t), and the rod of the
second family is (c + t s, s - t c, t). The points (c, s) come from rational numbers u, with c = (1 - u^2)/(1 + u^2) and
s = 2u/(1 + u^2), and the program checks with exact fractions that the rods lie on the surface. The view is parallel:
a point (x, y, z) goes to (x, z + K y), so that the back half of the surface (y > 0) is a little higher.
"""

from fractions import Fraction as F
import math

from mhb.figlib import FULL, figure

H = F(6, 5)          # the rods go from z = -H to z = H
K = 0.28             # the tilt of the view
N = 14               # the number of rods in each family


def circle_point(u):
    """The point of the unit circle with the rational parameter u."""
    return ((1 - u * u) / (1 + u * u), 2 * u / (1 + u * u))


def rod(c, s, t, fam):
    """The point with the height t on the rod through (c, s, 0) of the family fam (1 or 2)."""
    if fam == 1:
        return (c - t * s, s + t * c, t)
    return (c + t * s, s - t * c, t)


for u in (F(0), F(1, 3), F(1, 2), F(2), F(-3, 7)):
    c, s = circle_point(u)
    assert c * c + s * s == 1
    for t in (-H, F(-1, 2), F(0), F(2, 3), H):
        for fam in (1, 2):
            x, y, z = rod(c, s, t, fam)
            assert x * x + y * y == z * z + 1


def view(p):
    return (p[0], p[2] + K * p[1])


def draw_rod(a, th, fam, color):
    c, s = math.cos(th), math.sin(th)
    h = float(H)
    pts = [rod(c, s, -h + 2 * h * i / 60, fam) for i in range(61)]
    # split the rod into a front part (y < 0) and a back part (y >= 0)
    run, front = [pts[0]], pts[0][1] < 0
    for p in pts[1:]:
        if (p[1] < 0) != front:
            run.append(p)
            a.polyline([view(q) for q in run], color=color if front else "muted", width=1.1 if front else 0.5)
            run, front = [p], p[1] < 0
        else:
            run.append(p)
    a.polyline([view(q) for q in run], color=color if front else "muted", width=1.1 if front else 0.5)


def ellipse(a, z, r, **kw):
    a.polyline([view((r * math.cos(2 * math.pi * i / 120), r * math.sin(2 * math.pi * i / 120), z))
                for i in range(121)], **kw)


ALT = ("A waisted surface like a cooling tower, drawn with straight rods. In front, one family of rods leans "
       "to the right and is drawn in black, and the other family leans to the left and is drawn in colour. "
       "The rods end on a top circle and on a bottom circle, and a middle circle marks the waist of the surface.")


@figure("g25-shlt-rods", size=(FULL * 0.9, 3.2), alt=ALT)
def plot(a):
    h = float(H)
    r = math.sqrt(1 + h * h)
    ellipse(a, -h, r, color="muted", width=0.6)
    ellipse(a, h, r, color="muted", width=0.6)
    for i in range(N):
        th = 2 * math.pi * (i + 0.5) / N
        draw_rod(a, th, 1, "ink")
        draw_rod(a, th, 2, "accent")
    ellipse(a, 0.0, 1.0, color="ink", width=1.4)
    a.label(view((1.0, 0.0, 0.0)), r"z = 0", pos="right")
