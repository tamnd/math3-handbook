"""N7, Chapter 11, fig:gelf-circle. A character of l^1(Z) as a point of the unit circle.

A character phi is fixed by w = phi(e_1), a point of the unit circle; here w = e^{0.9 i}. The values phi(e_n) = w^n
for n = 1, ..., 5 go round the circle by the angle 0.9 at each step, and phi(e_{-1}) = w^{-1} is the mirror image
of w in the real axis. The program checks |w^n| = 1, that w^{-1} is the conjugate of w, and that the six points are
at least 0.3 apart.
"""

import cmath
import itertools

from mhb.figlib import HALF, figure

THETA = 0.9
W = cmath.exp(1j * THETA)
POW = {n: W ** n for n in range(1, 6)}
WINV = 1 / W
assert all(abs(abs(z) - 1) < 1e-12 for z in POW.values())
assert abs(WINV - W.conjugate()) < 1e-12
assert min(abs(p - q) for p, q in itertools.combinations(list(POW.values()) + [WINV], 2)) > 0.3

ALT = ("The unit circle in the complex plane. A point w is marked on it at the angle 0.9 radians, about 52 degrees, "
       "and the points w^2, w^3, w^4 and w^5 follow it counterclockwise at equal steps. The point w^{-1} sits below "
       "the real axis at the mirror image of w, joined to w by a dashed vertical segment.")


@figure("n7-gelf-circle", size=(HALF, 2.5), aspect="equal", alt=ALT)
def circle(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(),
           yticks=(), over=0.15, zero="")
    c.circle((0, 0), 1, color="muted", width=0.6)
    c.helper((W.real, W.imag), (WINV.real, WINV.imag))
    for n, z in POW.items():
        ang = cmath.phase(z) * 180 / cmath.pi
        c.point((z.real, z.imag), "w" if n == 1 else f"w^{n}", pos=ang, color="series1", gap=4)
    c.point((WINV.real, WINV.imag), "w^{-1}", pos=cmath.phase(WINV) * 180 / cmath.pi, color="series2", gap=4)
