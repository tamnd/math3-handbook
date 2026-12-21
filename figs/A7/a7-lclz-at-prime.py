"""A7, Chapter 2, fig:lclz-at-prime. The primes of k[x, y] inside m = (x, y), drawn as curves through the origin.

Spec k[x, y]_m keeps the primes inside m: the point m, the curves V(f) for irreducible f with f(0, 0) = 0, and the
generic point (0). The program checks that the drawn solid curves pass through the origin and the dashed circle does
not, so the prime of the circle is not inside m and is lost.
"""

import math

from mhb.figlib import WIDE, figure, tint

KEPT = {"y - x": lambda x, y: y - x, "y - x^2": lambda x, y: y - x * x, "x + 2y": lambda x, y: x + 2 * y}
CX, CY, CR = -1.0, -0.35, 0.28


def lost(x, y):
    return (x - CX) ** 2 + (y - CY) ** 2 - CR ** 2


assert all(f(0, 0) == 0 for f in KEPT.values())
assert lost(0, 0) != 0
R = 1.4
CIRCLE = [(CX + CR * math.cos(t / 60 * math.pi), CY + CR * math.sin(t / 60 * math.pi)) for t in range(121)]
assert all(abs(lost(x, y)) < 1e-9 and abs(x) < R and abs(y) < R for x, y in CIRCLE)
# the circle stays clear of the three kept curves
assert all(abs(y - x) > 0.2 and abs(x + 2 * y) > 0.2 and abs(y - x * x) > 0.2 for x, y in CIRCLE)

ALT = ("A square with a light shading, labeled (0). Three solid curves pass through a dot at the centre, labeled "
       "(x, y): the line y = x, the line x + 2y = 0 and the parabola y = x^2. A dashed circle that misses the centre is "
       "labeled as lost.")

COL = "accent"


@figure("a7-lclz-at-prime", size=(WIDE * 0.6, 2.0), alt=ALT)
def at_prime(c):
    c.region([(-R, -R), (R, -R), (R, R), (-R, R)], color=COL, k=0.88)
    c.label((R - 0.2, -R + 0.2), "(0)", pos="center", size="footnotesize")
    c.curve([(-R, -R), (R, R)], color=COL)
    c.label((R, R), "V(y - x)", pos="right", size="footnotesize")
    c.curve([(-R, R / 2), (R, -R / 2)], color=COL)
    c.label((R, -R / 2), "V(x + 2y)", pos="right", size="footnotesize")
    xs = [-1.18 + 2.36 * k / 80 for k in range(81)]
    c.curve([(x, x * x) for x in xs], color=COL)
    c.label((-1.18, 1.18 ** 2), "V(y - x^2)", pos="left", size="footnotesize")
    c.path(CIRCLE, color="muted", width=0.7, dash="dashed")
    c.text((CX, CY + CR + 0.05), "lost", pos="above", size="footnotesize")
    c.point((0, 0), color=COL)
    c.label((0.08, -0.08), "(x, y)", pos="below right", size="footnotesize", halo=True)
