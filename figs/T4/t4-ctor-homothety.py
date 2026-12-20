"""T4, Chapter 8, fig:ctor-homothety.

The square lattice Lambda = varpi (Z + Zi) of y^2 = x^3 - x, with varpi = pi/M(sqrt 2, 1) = 2.62206, and the
homothetic lattice u Lambda with u = (1 + i)/2, the lattice of y^2 = x^3 + 4x. The points of Lambda are open
circles, those of u Lambda filled dots; since Lambda = (1 - i) u Lambda, every open circle has a dot inside. The
shaded square of Lambda has corners 0, varpi, varpi(1 + i), varpi i; its image under z -> uz has corners 0,
varpi(1 + i)/2, varpi i, varpi(-1 + i)/2, turned by 45 degrees and smaller by |u| = 1/sqrt 2.

The method: the program computes varpi by the AGM, checks u^4 = -1/4 (so x = u^2 x', y = u^3 y' takes
y^2 = x^3 - x to y'^2 = x'^3 + 4x'), checks Lambda inside u Lambda, and draws the points in a window.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


VARPI = math.pi / agm(math.sqrt(2), 1)
assert abs(VARPI - 2.622057554292) < 1e-11
U = (1 + 1j) / 2
assert abs(U ** 4 + 0.25) < 1e-15 and abs(abs(U) - 1 / math.sqrt(2)) < 1e-15
assert abs(cmath.phase(U) - math.pi / 4) < 1e-15
# Lambda = (1 - i) u Lambda: 1 and i are Z-combinations of u and u i
assert (1 - 1j) * U == 1 and (1 - 1j) * U * 1j == 1j
X0, X1, Y0, Y1 = -4.2, 4.2, -1.6, 4.2


def inside(z):
    return X0 + 0.1 <= z.real <= X1 - 0.1 and Y0 + 0.1 <= z.imag <= Y1 - 0.1


LAM = [VARPI * complex(m, n) for m in range(-3, 4) for n in range(-3, 4)]
ULAM = [U * VARPI * complex(m, n) for m in range(-6, 7) for n in range(-6, 7)]
assert all(any(abs(z - w) < 1e-12 for w in ULAM) for z in LAM if inside(z))

ALT = ("A square grid of open circles, and a finer grid of dots turned by 45 degrees; every open circle has a dot in "
       "it. A shaded square with a corner at 0 sits on the open circles, and a smaller shaded square, turned by 45 "
       "degrees, sits on the dots with the same corner at 0. A curved arrow goes from the first square to the second.")


@figure("t4-ctor-homothety", size=(FULL * 0.8, 2.6), alt=ALT)
def homothety(a):
    a.view(X0, X1, Y0, Y1)
    sq = [0, VARPI, VARPI * (1 + 1j), VARPI * 1j]
    a.region([(z.real, z.imag) for z in sq], color="series1", k=0.88, edge="series1")
    usq = [U * z for z in sq]
    a.region([(z.real, z.imag) for z in usq], color="series2", k=0.8, edge="series2")
    for z in LAM:
        if inside(z):
            a.point((z.real, z.imag), r=3.2, color="series1", hollow=True)
    for z in ULAM:
        if inside(z):
            a.point((z.real, z.imag), r=1.5, color="series2")
    a.label((0, 0), "0", pos="below", gap=5)
    a.label((VARPI, 0), r"\varpi", pos="below right", gap=4)
    a.label((-VARPI / 2, VARPI / 2), r"u\varpi i", pos="left", gap=5)
    a.arc((0, 0), 2.05, 8, 37, color="ink", width=0.8, arrow="->")
    a.label((2.05 * math.cos(math.radians(22)), 2.05 * math.sin(math.radians(22))), r"z \mapsto uz", pos="right", gap=4)
