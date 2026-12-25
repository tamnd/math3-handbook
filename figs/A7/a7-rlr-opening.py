"""A7, Chapter 11, fig:rlr-opening. The cusp y^2 = x^3 with its tangent line at (1, 1).

The curve has the parameter form (t^2, t^3). The program checks the points, checks that the line 2(y - 1) = 3(x - 1)
meets the curve at t = 1 with multiplicity 2, and checks that y^2 - x^3 has no linear term at the origin.
"""

from mhb.figlib import WIDE, figure

T = [-1.25 + 2.55 * k / 140 for k in range(141)]
CUSP = [(t * t, t ** 3) for t in T]
assert all(abs(y * y - x ** 3) < 1e-9 for x, y in CUSP)
line = lambda x: 1 + 1.5 * (x - 1)
for t in T:   # 2(t^3 - 1) - 3(t^2 - 1) = (t - 1)^2 (2t + 1)
    assert abs(2 * (t ** 3 - 1) - 3 * (t * t - 1) - (t - 1) ** 2 * (2 * t + 1)) < 1e-9
F = lambda x, y: y * y - x ** 3
E = 1e-5
assert abs(F(E, 0) - F(-E, 0)) / (2 * E) < 1e-6 and abs(F(0, E) - F(0, -E)) / (2 * E) < 1e-6
assert abs((F(1 + E, 1) - F(1 - E, 1)) / (2 * E) + 3) < 1e-6 and abs((F(1, 1 + E) - F(1, 1 - E)) / (2 * E) - 2) < 1e-6

ALT = ("A curve that comes from the upper right down to the origin, turns back there in a sharp corner, and goes to the "
       "lower right. A thin straight line touches the upper branch at the marked point (1, 1). The origin is marked too.")


@figure("a7-rlr-opening", size=(WIDE * 0.5, 2.5), alt=ALT)
def opening(c):
    c.axes(-0.5, 2.0, -2.0, 2.3, xticks=(), yticks=())
    c.path(CUSP, color="accent", width=1.3)
    c.segment((0.45, line(0.45)), (1.75, line(1.75)), color="ink", width=0.9)
    c.point((1, 1), color="ink")
    c.label((1, 1), "(1, 1)", pos="right", size="footnotesize", gap=5)
    c.point((0, 0), color="ink")
