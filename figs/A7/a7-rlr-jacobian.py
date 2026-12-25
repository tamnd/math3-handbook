"""A7, Chapter 11, fig:rlr-jacobian. The twisted cubic (t, t^2, t^3) with the rows of the Jacobian matrix.

The rows at t are (-2t, 1, 0) and (-3t^2, 0, 1), the gradients of y - x^2 and z - x^3. The program checks that they are the
derivatives, that they are perpendicular to the tangent vector (1, 2t, 3t^2), and that they are linearly independent.
"""

import math

from mhb.figlib import WIDE, figure

AZ, EL = math.radians(-132), math.radians(10)
LEN = 0.85


def project(p):
    x, y, z = p
    u, v = -x * math.sin(AZ) + y * math.cos(AZ), x * math.cos(AZ) + y * math.sin(AZ)
    return (u, z * math.cos(EL) - v * math.sin(EL))


point = lambda t: (t, t * t, t ** 3)
rows = lambda t: ((-2 * t, 1, 0), (-3 * t * t, 0, 1))
dot = lambda a, b: sum(p * q for p, q in zip(a, b))
F = (lambda x, y, z: y - x * x, lambda x, y, z: z - x ** 3)
E = 1e-5
for t in (-1, 0, 1):
    p = point(t)
    for f, row in zip(F, rows(t)):
        assert f(*p) == 0 and dot(row, (1, 2 * t, 3 * t * t)) == 0
        for j in range(3):
            q = [list(p), list(p)]
            q[0][j] += E
            q[1][j] -= E
            assert abs((f(*q[0]) - f(*q[1])) / (2 * E) - row[j]) < 1e-6
    r, s = rows(t)
    assert r[1] * s[2] - r[2] * s[1] == 1       # the minor of the last two columns

ALT = ("A space curve that rises from the lower left, is flat near the middle and then turns up steeply. At three marked "
       "points, t = -1, 0 and 1, two arrows start, a black one and a grey one, in different directions across the curve.")


@figure("a7-rlr-jacobian", size=(WIDE * 0.62, 2.8), alt=ALT)
def jacobian(c):
    c.path([project(point(-1.22 + 2.44 * k / 120)) for k in range(121)], color="accent", width=1.4)
    for t, pos in ((-1, "below right"), (0, "below right"), (1, "right")):
        p = point(t)
        for row, col in zip(rows(t), ("ink", "muted")):
            n = math.sqrt(dot(row, row))
            c.arrow(project(p), project([a + LEN * b / n for a, b in zip(p, row)]), color=col, width=0.9)
        c.point(project(p), color="ink")
        c.label(project(p), f"t = {t}", pos=pos, size="footnotesize", gap=4)
