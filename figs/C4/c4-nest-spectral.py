"""C4, Chapter 7, fig:nest-spectral. The eigenvalues of the iteration matrix of the heavy ball in the complex plane.

For a quadratic with eigenvalues lambda in [mu, L] = [1, 100], so kappa = 100, the heavy ball with
alpha = 4/(sqrt L + sqrt mu)^2 = 4/121 and beta = ((sqrt L - sqrt mu)/(sqrt L + sqrt mu))^2 = 81/121 acts on each
eigenvector by the 2 x 2 matrix [[1 + beta - alpha lambda, -beta], [1, 0]]. Its eigenvalues are the roots of
z^2 - (1 + beta - alpha lambda) z + beta. The program takes 25 values of lambda spaced evenly in [1, 100] and checks
that every root has modulus sqrt(beta) = 9/11 (TestHeavyBallSpectrum): at lambda = 1 the root is the double root
9/11, at lambda = 100 the double root -9/11, and between them the roots are complex conjugates on the circle of
radius 9/11. For comparison it draws the eigenvalues 1 - 2 lambda/101 of gradient descent with its best step
2/(mu + L), which fill the real segment [-99/101, 99/101], close to the unit circle."""

import cmath
import math

from mhb.figlib import FULL, figure

MU, L = 1.0, 100.0
ALPHA = 4 / (math.sqrt(L) + math.sqrt(MU)) ** 2
BETA = ((math.sqrt(L) - math.sqrt(MU)) / (math.sqrt(L) + math.sqrt(MU))) ** 2
R = math.sqrt(BETA)
assert abs(ALPHA - 4 / 121) < 1e-15 and abs(BETA - 81 / 121) < 1e-15 and abs(R - 9 / 11) < 1e-15

LAMS = [MU + (L - MU) * i / 24 for i in range(25)]
ROOTS = []
for lam in LAMS:
    c = 1 + BETA - ALPHA * lam
    d = cmath.sqrt(c * c - 4 * BETA)
    ROOTS += [(c + d) / 2, (c - d) / 2]
assert all(abs(abs(z) - R) < 1e-7 for z in ROOTS)
assert abs(ROOTS[0] - R) < 1e-7 and abs(ROOTS[-1] + R) < 1e-7
GD = [1 - 2 * lam / (MU + L) for lam in LAMS]
assert abs(max(abs(g) for g in GD) - 99 / 101) < 1e-12

N = 240
ALT = ("The complex plane with the unit circle dashed and a smaller circle of radius 9/11 drawn solid. Fifty dots, "
       "the eigenvalues of the heavy ball for 25 values of lambda, lie on the smaller circle: they start at 9/11 on "
       "the positive real axis, spread in conjugate pairs above and below the axis, and meet again at -9/11. Hollow "
       "dots on the real axis, the eigenvalues of gradient descent, fill the segment from -0.98 to 0.98, nearly "
       "touching the unit circle.")


@figure("c4-nest-spectral", size=(FULL, 2.7), alt=ALT)
def spectral(c):
    c.view(-1.75, 1.75, -1.18, 1.18)
    c.segment((-1.35, 0), (1.35, 0), color="muted", width=0.4)
    c.segment((0, -1.12), (0, 1.12), color="muted", width=0.4)
    c.circle((0, 0), 1.0, color="muted", width=0.6, dash="dashed")
    c.circle((0, 0), R, color="ink", width=0.7)
    for g in GD:
        c.point((g, 0), color="series1", hollow=True, r=1.5)
    for z in ROOTS:
        c.point((z.real, z.imag), color="series3", r=1.5)
    c.label((1.0, 0), "1", pos="below right", size="footnotesize")
    c.label((R, 0), "9/11", pos="above right", size="footnotesize", halo=True)
    c.label((-R, 0), "-9/11", pos="above left", size="footnotesize", halo=True)
    c.label((math.cos(2.2), math.sin(2.2)), r"\lvert z \rvert = 1", pos="above left", size="footnotesize")
    c.label((R * math.cos(1.0), R * math.sin(1.0)), r"\lvert z \rvert = 9/11", pos="above right",
            size="footnotesize", halo=True)
    c.label((0, 1.12), r"\operatorname{Im} z", pos="right", size="footnotesize")
    c.label((1.35, 0), r"\operatorname{Re} z", pos="right", size="footnotesize")
