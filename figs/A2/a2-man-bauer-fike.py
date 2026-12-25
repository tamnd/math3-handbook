"""A2, Chapter 13, fig:man-bauer-fike. A normal matrix keeps its eigenvalues; a Jordan block does not.

Both matrices are 8 x 8 and both are perturbed by 60 random complex matrices E with |E|_2 = 10^-4; the program plots
all the eigenvalues of A + E. Panel (a): A = 0.3 C, with C the cyclic shift, is normal with eigenvalues 0.3 times the
eighth roots of unity. By the Bauer-Fike theorem with kappa(V) = 1 every perturbed eigenvalue is within 10^-4 of an
eigenvalue of A, and the dots sit on the eight points. Panel (b): A = J_8(0), the nilpotent Jordan block. Its single
eigenvalue 0 splits into eight values near the circle of radius (10^-4)^(1/8) = 0.316 (dashed), so a change of
10^-4 in A moves the eigenvalues by about 0.3. The program checks both statements.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(1960)
EPS = 1e-4
C = np.roll(np.eye(8), 1, axis=0)
NORMAL = 0.3 * C
JORDAN = np.diag(np.ones(7), 1)
ROOTS = [0.3 * cmath.exp(2j * cmath.pi * k / 8) for k in range(8)]
assert np.allclose(NORMAL @ NORMAL.T, NORMAL.T @ NORMAL)


def perturbed(a):
    out = []
    for _ in range(60):
        e = RNG.standard_normal((8, 8)) + 1j * RNG.standard_normal((8, 8))
        e *= EPS / np.linalg.norm(e, 2)
        out.extend(np.linalg.eigvals(a + e))
    return np.array(out)


PN = perturbed(NORMAL)
PJ = perturbed(JORDAN)
assert max(min(abs(z - w) for w in ROOTS) for z in PN) <= EPS * (1 + 1e-6)
RJ = EPS ** (1 / 8)
assert abs(RJ - 0.316) < 1e-3
assert 0.6 * RJ < np.abs(PJ).mean() < 1.2 * RJ and np.abs(PJ).max() < 1.5 * RJ

ALT = ("Two panels at the same scale. Left: eight tight dots at the eighth roots of unity scaled to radius 0.3. "
       "Right: many dots scattered in a ring just inside a dashed circle of radius about 0.32 centred at 0, where "
       "the Jordan block has its only eigenvalue.")


@figure("a2-man-bauer-fike", size=(FULL, 2.4), panels=2, alt=ALT)
def bauer_fike(a, b):
    a.axes(-0.5, 0.5, -0.5, 0.5, xticks=[-0.3, 0, 0.3], yticks=[-0.3, 0.3], xlabel="", ylabel="", over=0.05)
    b.axes(-0.5, 0.5, -0.5, 0.5, xticks=[], yticks=[], xlabel="", ylabel="", over=0.05)
    for z in PN:
        a.point((z.real, z.imag), color="accent", r=1.2)
    b.circle((0, 0), RJ, color="muted", width=style.CONSTR, dash="dashed")
    for z in PJ:
        b.point((z.real, z.imag), color="accent", r=0.9)
    b.point((0, 0), color="ink", hollow=True, r=1.8)
    a.caption = r"normal: $0.3\,C$"
    b.caption = r"Jordan block $J_8(0)$"
