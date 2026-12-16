"""S20, Chapter 11, fig:igs-koch (03-igs-pictures.md).

The first four shapes of the Koch snowflake: an equilateral triangle of side 1, and the shapes after one, two and
three steps. Each step replaces every side by four sides one third as long, with a tooth that points outwards. The
asserts check the number of sides 3 * 4^n, the perimeter 3 * (4/3)^n, and the area with the shoelace formula
against A_0 * (1 + 1/3 + 4/27 + ...), the partial sums of ex:igs-koch.
"""
import math
from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def step(pts):
    out = []
    n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        dx, dy = (x1 - x0) / 3, (y1 - y0) / 3
        a = (x0 + dx, y0 + dy)
        b = (x0 + 2 * dx, y0 + 2 * dy)
        # the tooth points outwards: the polygon runs clockwise, so turn the side by +60 degrees
        ang = math.radians(60)
        tx = a[0] + dx * math.cos(ang) - dy * math.sin(ang)
        ty = a[1] + dx * math.sin(ang) + dy * math.cos(ang)
        out += [(x0, y0), a, (tx, ty), b]
    return out


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1]
                   for i in range(len(p)))) / 2


def perim(p):
    return sum(math.dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


H = math.sqrt(3) / 2
SHAPES = [[(0.0, 0.0), (0.5, H), (1.0, 0.0)]]
for _ in range(3):
    SHAPES.append(step(SHAPES[-1]))
A0 = area(SHAPES[0])
AREAS = [Q(1), Q(4, 3), Q(40, 27), Q(376, 243)]
for n, s in enumerate(SHAPES):
    assert len(s) == 3 * 4 ** n
    assert abs(perim(s) - 3 * (4 / 3) ** n) < 1e-9
    assert abs(area(s) / A0 - float(AREAS[n])) < 1e-9
    assert AREAS[n] == 1 + sum(Q(1, 3) * Q(4, 9) ** (k - 1) for k in range(1, n + 1))
assert min(y for _, y in SHAPES[1]) < -0.2   # the teeth point outwards


@figure("s20-igs-koch", size=(FULL, 1.5), panels=4, alt="Four shapes in a row: a triangle, a six-pointed star, and two snowflakes with more and more small teeth on their edges. Each shape is a little larger in area than the one before, but the edges get longer and more jagged.")
def koch(*cs):
    for c, s in zip(cs, SHAPES):
        c.region(s, color="accent", k=0.75, edge="ink", width=0.5)
