"""A7, Chapter 5, fig:intx-counterexample. Going down fails for A in k[x, y], with A = {f : f(0, y) = f(1, y)}.

The lines x = 0 and x = 1 are glued point by point, so the origin and (1, 0) give one point of Spec A. The line
x + y = 1 passes through (1, 0) and (0, 1) but not through the origin. The program checks, with polynomials as
functions on a grid, that x^2 - x, (x + y - 1)(y - x) and x(x - 1)(y - x) lie in A, that x + y - 1 is -1 at the
origin and 0 at (1, 0), and that x(x - 1)(y - x) does not vanish on the line x + y = 1.
"""

from fractions import Fraction as Q

from mhb.figlib import WIDE, figure, tint

YS = [Q(k, 3) for k in range(-6, 7)]


def in_A(f):
    return all(f(0, y) == f(1, y) for y in YS)


assert in_A(lambda x, y: x * x - x)
assert in_A(lambda x, y: (x + y - 1) * (y - x))
assert in_A(lambda x, y: x * (x - 1) * (y - x))
assert not in_A(lambda x, y: x)
line = lambda x, y: x + y - 1
assert line(0, 0) == -1 and line(1, 0) == 0 and line(0, 1) == 0
assert any(x * (x - 1) * ((1 - x) - x) != 0 for x in (Q(1, 3), Q(2, 3)))

ALT = ("A square piece of the plane. The vertical lines x = 0 and x = 1 are drawn in accent colour, with short "
       "double arrows between them to show the gluing. The origin is a filled dot labeled q = (x, y), and (1, 0) is "
       "a filled dot. A black line x + y = 1 runs through (1, 0) and (0, 1) and misses the origin.")

COL = "accent"


@figure("a7-intx-counterexample", size=(WIDE * 0.85, 2.3), alt=ALT)
def counterexample(c):
    c.segment((-0.6, 0), (1.7, 0), color="muted", width=0.4)
    c.label((1.7, 0), "x", pos="right", size="footnotesize")
    for x in (0, 1):
        c.segment((x, -0.8), (x, 1.5), color=COL, width=1.2)
    for y in (-0.5, 0.5, 1.2):
        c.arrow((0.08, y), (0.92, y), color=tint(COL, 0.5), width=0.5, both=True)
    c.segment((-0.45, 1.45), (1.6, -0.6), color="ink", width=0.8)
    c.label((1.6, -0.6), "x + y = 1", pos="right", size="footnotesize")
    c.point((0, 0), r"\mathfrak{q} = (x, y)", pos="above left", color=COL, r=2.2, size="footnotesize")
    c.point((1, 0), "(1, 0)", pos="below left", color=COL, r=2.2, size="footnotesize")
    c.point((0, 1), "(0, 1)", pos="left", color="ink", r=1.5, size="footnotesize")
    c.label((0, 1.5), "x = 0", pos="above", size="scriptsize", color="muted")
    c.label((1, 1.5), "x = 1", pos="above", size="scriptsize", color="muted")
