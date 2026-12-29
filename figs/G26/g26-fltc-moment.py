"""G26, Chapter 4, fig:fltc-moment. The moment curve in R^3 and a plane that meets it three times.

The plane is 3/4 - 5/4 x1 - x2 + x3 = 0. On the curve gamma(t) = (t, t^2, t^3) its left side is
p(t) = t^3 - t^2 - 5/4 t + 3/4 = (t + 1)(t - 1/2)(t - 3/2). The program checks the factorization at many points in
exact arithmetic, checks that gamma(-1), gamma(1/2), gamma(3/2) lie on the plane, and draws the curve solid where
p > 0 and dashed where p < 0. The picture is the linear projection (x1, x2, x3) -> (x1 + 0.4 x2, 1.5 q(x) + 0.3 x2)
with q(x) = 3/4 - 5/4 x1 - x2 + x3, of the curve and of the part of the plane over the rectangle -1.5 <= x1 <= 2,
-0.2 <= x2 <= 3.5. It sees the plane nearly edge on: a point of the curve is drawn above the point of the plane with
the same x1 and x2 exactly where p > 0, and the program checks this at samples away from the roots.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure


def p(t):
    return Fr(3, 4) - Fr(5, 4) * t - t * t + t ** 3


for k in range(-30, 31):
    t = Fr(k, 7)
    assert p(t) == (t + 1) * (t - Fr(1, 2)) * (t - Fr(3, 2))
ROOTS = [Fr(-1), Fr(1, 2), Fr(3, 2)]
assert all(p(t) == 0 for t in ROOTS)
assert p(Fr(-13, 10)) < 0 and p(0) > 0 and p(1) < 0 and p(Fr(9, 5)) > 0


def plane_x3(x1, x2):
    return -0.75 + 1.25 * x1 + x2


def screen(x):
    x1, x2, x3 = x
    return (x1 + 0.4 * x2, 1.5 * (0.75 - 1.25 * x1 - x2 + x3) + 0.3 * x2)


def gamma(t):
    return (t, t * t, t ** 3)


T0, T1 = -1.3, 1.8
CUTS = [T0, -1.0, 0.5, 1.5, T1]
PIECES = []
for a, b in zip(CUTS, CUTS[1:]):
    n = 60
    ts = [a + (b - a) * i / n for i in range(n + 1)]
    mid = (a + b) / 2
    PIECES.append(([screen(gamma(t)) for t in ts], float(p(Fr(mid))) > 0))
assert [s for _, s in PIECES] == [False, True, False, True]
for k in range(-130, 181):
    t = k / 100
    if min(abs(t - float(r)) for r in ROOTS) > 0.05:
        y = screen(gamma(t))[1]
        assert (y > 0.3 * t * t) == (p(Fr(k, 100)) > 0)  # the plane point with the same x1, x2 is at height 0.3 x2

PATCH = [screen((x1, x2, plane_x3(x1, x2))) for x1, x2 in ((-1.5, -0.2), (2.0, -0.2), (2.0, 3.5), (-1.5, 3.5))]

ALT = ("A shaded parallelogram, a piece of a plane seen from above at an angle, and a curve that rises from the lower left to the "
       "upper right and crosses the plane three times, at dots marked t = -1, t = 0.5 and t = 1.5. The curve is "
       "dashed before the first crossing and between the second and the third, and solid between the first and the "
       "second and after the third; the solid parts rise above the plane and the dashed parts dip below it.")


@figure("g26-fltc-moment", size=(3.6, 3.3), alt=ALT)
def moment(c):
    c.region(PATCH, color="accent", edge="muted", width=0.4)
    for pts, pos in PIECES:
        c.curve(pts, color="ink", width=1.2, dash="solid" if pos else "dashed")
    for t, where in zip(ROOTS, ("right", "above right", "above left")):
        c.point(screen(gamma(float(t))), f"t = {float(t):g}", pos=where, r=1.8, halo=True)
    c.label(screen(gamma(T1)), "\\gamma", pos="right")
