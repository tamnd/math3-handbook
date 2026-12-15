"""A2, Chapter 11, fig:tp-spiral. A real 2 x 2 matrix with no real eigenvalue turns and shrinks the plane.

A = [[0.8, -0.6], [0.5, 0.7]] has the eigenvalues 0.75 +- 0.5454 i, of modulus sqrt(0.86) = 0.9274. The program
takes lambda = a + ib with b > 0 and an eigenvector u = x + iy of the complexification, A u = lambda u, so that
A x = a x - b y and A y = b x + a y (u is scaled by a complex number so that x and y do not lie on the axes). The orbit A^k p of p = (1.6, 0.4) for k = 0, ..., 14 is
drawn as dots, and the curve through them is A^t p for real t, computed in the basis (x, y), where A acts as r times a
rotation. The vectors x and y are drawn from the origin.
"""

import cmath
import math

import numpy as np

from mhb.figlib import WIDE, figure, style

A = np.array([[0.8, -0.6], [0.5, 0.7]])
LAM, U = np.linalg.eig(A)
k = int(np.argmax(LAM.imag))
LA, U0 = LAM[k], U[:, k]
U0 = U0 / U0[0] * 0.7 * cmath.exp(0.6j)
X, Y = U0.real, U0.imag
a, b = LA.real, LA.imag
assert abs(a - 0.75) < 1e-12 and abs(b - math.sqrt(0.2975)) < 1e-12
assert np.allclose(A @ X, a * X - b * Y) and np.allclose(A @ Y, b * X + a * Y)
R, TH = abs(LA), cmath.phase(LA)
assert abs(R - math.sqrt(0.86)) < 1e-12
P = np.column_stack([X, Y])
P0 = np.array([1.6, 0.4])
C0 = np.linalg.solve(P, P0)


def at(t):
    """A^t p0 for real t: in the basis (x, y) the matrix of A is r times the rotation by -theta."""
    c, s = math.cos(TH * t), math.sin(TH * t)
    q = R ** t * np.array([[c, s], [-s, c]]) @ C0
    return P @ q


ORBIT = [np.linalg.matrix_power(A, n) @ P0 for n in range(15)]
assert all(np.allclose(at(n), ORBIT[n]) for n in range(15))
CURVE = [at(t) for t in np.linspace(0, 14, 400)]

ALT = ("A spiral in the plane that turns counterclockwise and moves in towards the origin. Dots mark the points p, Ap, "
       "A squared p and so on, from p = (1.6, 0.4). Two short arrows from the origin show the real part x and the "
       "imaginary part y of a complex eigenvector.")


@figure("a2-tp-spiral", size=(WIDE, 2.6), alt=ALT)
def spiral(c):
    c.segment((-1.6, 0), (1.8, 0), color="muted", width=style.CONSTR)
    c.segment((0, -1.4), (0, 1.5), color="muted", width=style.CONSTR)
    c.curve(CURVE, color="muted", width=style.CTRL)
    for n, p in enumerate(ORBIT):
        c.point(p, color="accent", r=1.5)
    c.label(ORBIT[0], "p", pos="right")
    c.label(ORBIT[1], "Ap", pos="above right")
    c.label(ORBIT[2], "A^2 p", pos="above")
    c.arrow((0, 0), X, color="ink", width=style.CURVE, label="x", pos="right")
    c.arrow((0, 0), Y, color="ink", width=style.CURVE, label="y", pos="below")
