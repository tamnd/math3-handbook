"""A11, Chapter 2, fig:lnag-components. The two components of O_2, drawn as the real points of O_2 for x^2 + y^2.

A real 2 x 2 matrix g with g^T g = 1 is a rotation r(s) = (cos s, -sin s; sin s, cos s) or a reflection
f(s) = (cos s, sin s; sin s, -cos s). The program checks for many s that both are orthogonal, that det r(s) = 1 and
det f(s) = -1, and that f(s) = r(s) f(0), so the second circle is the coset r f(0) of the first. Each circle is drawn
by its first column (cos s, sin s).
"""

import math

from mhb.figlib import FULL, figure


def rot(s):
    return ((math.cos(s), -math.sin(s)), (math.sin(s), math.cos(s)))


def refl(s):
    return ((math.cos(s), math.sin(s)), (math.sin(s), -math.cos(s)))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def transpose(a):
    return ((a[0][0], a[1][0]), (a[0][1], a[1][1]))


def close(a, b):
    return all(math.isclose(a[i][j], b[i][j], abs_tol=1e-12) for i in range(2) for j in range(2))


ONE = ((1.0, 0.0), (0.0, 1.0))
for k in range(24):
    s = 2 * math.pi * k / 24
    for g, d in ((rot(s), 1.0), (refl(s), -1.0)):
        assert close(mul(transpose(g), g), ONE)
        assert math.isclose(g[0][0] * g[1][1] - g[0][1] * g[1][0], d)
    assert close(refl(s), mul(rot(s), refl(0.0)))

ALT = ("Two circles side by side. The left circle is coloured and labelled SO_2, the identity component of O_2; it carries the black dot "
       "e at its rightmost point. The right circle is grey and labelled as the coset s times SO_2; it carries the dot "
       "s = diag(1, -1) at its rightmost point. The two circles do not meet.")

SHIFT = 3.0


@figure("a11-lnag-components", size=(FULL * 0.7, 1.9), alt=ALT)
def components(c):
    circle = [(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(121)]
    c.curve(circle)
    c.curve([(x + SHIFT, y) for x, y in circle], color="muted")
    c.point((1.0, 0.0), r=2.0)
    c.label((1.0, 0.0), "e", pos="right", gap=4)
    c.point((1.0 + SHIFT, 0.0), r=2.0)
    c.label((1.0 + SHIFT, 0.0), r"s", pos="right", gap=4)
    c.label((0.0, 0.0), r"\mathrm{SO}_2 = \mathrm{O}_2^\circ", pos="center", color="accent")
    c.label((SHIFT, 0.0), r"s\,\mathrm{SO}_2", pos="center", color="muted")
    c.label((SHIFT, -1.35), r"s = \operatorname{diag}(1, -1)", pos="center", size="footnotesize")
