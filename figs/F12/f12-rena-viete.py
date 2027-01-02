"""F12, Chapter 7, fig:rena-viete. The trigonometric rule for x^3 = 15x + 4: p = 15 = 3m^2 with m = sqrt 5, and
cos(theta) = q/(2m^3) = 2/(5 sqrt 5). On the circle of radius 2m the points at the angles
phi_k = (theta - 2 pi k)/3, k = 0, 1, 2, form an equilateral triangle, and their first coordinates are the roots 4,
-2 + sqrt 3 and -2 - sqrt 3. The program checks the angles, the roots and the triangle."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

p, q = 15.0, 4.0
m = math.sqrt(p / 3)
assert math.isclose(m, math.sqrt(5)) and abs(q) <= 2 * m ** 3
theta = math.acos(q / (2 * m ** 3))
PHI = [(theta - 2 * math.pi * k) / 3 for k in range(3)]
assert math.isclose(math.cos(PHI[0]), 2 / math.sqrt(5)) and math.isclose(math.sin(PHI[0]), 1 / math.sqrt(5))
R = 2 * m
PTS = [(R * math.cos(a), R * math.sin(a)) for a in PHI]
ROOTS = [pt[0] for pt in PTS]
for x, want in zip(ROOTS, (4.0, -2 + math.sqrt(3), -2 - math.sqrt(3))):
    assert math.isclose(x, want, abs_tol=1e-12) and abs(x ** 3 - p * x - q) < 1e-9
sides = [math.dist(PTS[i], PTS[(i + 1) % 3]) for i in range(3)]
assert all(math.isclose(s, R * math.sqrt(3)) for s in sides)
assert math.isclose(PHI[0] - PHI[1], 2 * math.pi / 3) and math.isclose(PHI[1] - PHI[2], 2 * math.pi / 3)

ALT = ("A circle of radius 2 times the square root of 5 about the origin, with the x axis and the y axis. Three "
       "points on the circle form an equilateral triangle. The first point is in the upper right at the angle "
       "phi 0, above the x axis; the second is near the bottom at the angle phi 1; the third is in the "
       "upper left at the angle phi 2. Dashed lines go from the points to the x axis at 4, -0.268 and -3.732.")
assert PTS[2][0] < 0 < PTS[2][1] and PTS[1][1] < -4 and 0 < PTS[0][1] < PTS[0][0]

LAB = [(r"\varphi_0", "above right"), (r"\varphi_1", "below"), (r"\varphi_2", "above left")]
RLAB = [("4", "below right"), (r"-2+\sqrt3", "below left"), (r"-2-\sqrt3", "below")]


@figure("f12-rena-viete", size=(3.4, 3.4), aspect="equal", alt=ALT)
def draw(c):
    c.axes(-5.0, 5.0, -5.0, 5.0, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    c.circle((0.0, 0.0), R, color="ink", width=style.CURVE)
    c.polygon(PTS, color="series1", width=style.VECTOR)
    for pt, (lab, pos), x, (rl, rpos) in zip(PTS, LAB, ROOTS, RLAB):
        c.segment((0.0, 0.0), pt, color="muted", width=style.CONSTR)
        c.segment(pt, (x, 0.0), color="muted", width=style.CONSTR, dash="dashed")
        c.point(pt, lab, pos=pos)
        c.point((x, 0.0), rl, pos=rpos, size="footnotesize", color="series1")
