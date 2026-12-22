"""A7, Chapter 11, fig:rlr-graded. The node y^2 = x^2 + x^3 with its tangent cones at (-1, 0) and at the origin.

With u = x + 1 the polynomial y^2 - x^2 - x^3 is y^2 - u + 2u^2 - u^3, with the lowest form -u. At the origin the lowest
form is y^2 - x^2. The program checks the expansion and both lowest forms by scaling.
"""

from mhb.figlib import WIDE, figure

T = [-1.42 + 2.84 * k / 160 for k in range(161)]
NODE = [(t * t - 1, t ** 3 - t) for t in T]
f = lambda x, y: y * y - x * x - x ** 3
assert all(abs(f(x, y)) < 1e-9 for x, y in NODE)
E = 1e-4
for a, b in ((0.7, 0.2), (-0.4, 1.0), (1.0, -1.0)):
    assert abs(f(a - 1, b) - (b * b - a + 2 * a * a - a ** 3)) < 1e-12
    assert abs(f(E * a - 1, E * b) / E - (-a)) < 10 * E
    assert abs(f(E * a, E * b) / E ** 2 - (b * b - a * a)) < 10 * E

ALT = ("Two panels with the same curve, which has a loop and crosses itself at the origin. Left, the leftmost point of the "
       "loop is marked, and one vertical straight line touches the curve there. Right, the origin is marked, and two straight "
       "lines cross there along the two branches.")


@figure("a7-rlr-graded", size=(WIDE * 0.92, 2.3), panels=2, alt=ALT)
def graded(c, d):
    c.path(NODE, color="accent", width=1.2)
    c.segment((-1, -1.1), (-1, 1.1), color="ink", width=0.9)
    c.point((-1, 0), color="ink")
    c.label((-1, 0), "(-1, 0)", pos="left", size="footnotesize", gap=5)
    c.label((-1, 1.1), "u = 0", pos="above", size="footnotesize", color="ink")
    d.path(NODE, color="accent", width=1.2)
    for s in (-1, 1):
        d.segment((-1.05, -1.05 * s), (1.05, 1.05 * s), color="ink", width=0.9)
    d.point((0, 0), color="ink")
    d.label((-1.05, 1.05), "y^2 - x^2 = 0", pos="above", size="footnotesize", color="ink")
