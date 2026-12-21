"""A7, Chapter 2, fig:lclz-away. The basic open set D(x) of Spec k[x, y], the plane with the line x = 0 removed.

The real points with x != 0 are shaded, and the line V(x) is dashed. Spec k[x, y]_x is D(x). The program checks on
a grid that seven points lie on the removed line, and that z = 1/a solves xz = 1 at each other point (a, b), so the
point lifts to the surface xz = 1 of k[x, y, z]/(xz - 1).
"""

from mhb.figlib import WIDE, figure, tint

GRID = [(i / 2, j / 2) for i in range(-3, 4) for j in range(-3, 4)]
D = [(a, b) for a, b in GRID if a != 0]
assert len(D) == len(GRID) - 7
assert all(abs(a * (1 / a) - 1) < 1e-12 for a, _ in D)   # z = 1/a solves xz = 1 on D(x)

ALT = ("A square, the real plane, shaded on the left and on the right of the vertical axis. The vertical axis is "
       "dashed and labeled V(x), the line that is removed. The shaded part is labeled D(x), the spectrum of k[x, y] "
       "with x inverted.")

COL = "accent"
R = 1.5


@figure("a7-lclz-away", size=(WIDE * 0.55, 1.9), alt=ALT)
def away(c):
    c.region([(-R, -R), (-0.04, -R), (-0.04, R), (-R, R)], color=COL, k=0.75)
    c.region([(0.04, -R), (R, -R), (R, R), (0.04, R)], color=COL, k=0.75)
    c.segment((0, -R), (0, R), color="ink", width=0.8, dash="dashed")
    c.label((0, R), "V(x)", pos="above", size="footnotesize")
    c.label((0.75, 0.6), "D(x)", pos="center", size="footnotesize", halo=True)
    c.label((-0.75, 0.6), "D(x)", pos="center", size="footnotesize", halo=True)
