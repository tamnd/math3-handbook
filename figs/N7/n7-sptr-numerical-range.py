"""N7, Chapter 8, fig:sptr-numerical-range. The numerical range of the matrix with the rows (i, 2) and (0, 1).

For a 2 x 2 upper triangular matrix with the diagonal a, b and the entry c above it, W(A) is the filled ellipse
with the foci a and b and the minor axis |c|. Here the foci are i and 1, at the distance sqrt 2, and the minor axis
is 2, so the sum of the distances of a boundary point to the foci is the major axis sqrt(2 + 4) = sqrt 6. The
program runs the algorithm of the section with 24 angles (in numpy, with eigh in place of the power method) and checks
that the 24 points satisfy this, and that random unit vectors give points inside the ellipse.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure

A = np.array([[1j, 2], [0, 1]])
F1, F2 = 1j, 1
MAJOR = math.sqrt(6)
M = 24


def boundary_points(m):
    pts = []
    for k in range(m):
        t = 2 * math.pi * k / m
        hm = (cmath.exp(-1j * t) * A + cmath.exp(1j * t) * A.conj().T) / 2
        x = np.linalg.eigh(hm)[1][:, -1]
        pts.append(complex(np.vdot(x, A @ x)))
    return pts


PTS = boundary_points(M)
assert all(abs(abs(p - F1) + abs(p - F2) - MAJOR) < 1e-12 for p in PTS)
rng = np.random.default_rng(8)
for _ in range(500):
    x = rng.normal(size=2) + 1j * rng.normal(size=2)
    x /= np.linalg.norm(x)
    p = complex(np.vdot(x, A @ x))
    assert abs(p - F1) + abs(p - F2) <= MAJOR + 1e-12


def ellipse(n=180):
    centre, half = (F1 + F2) / 2, (F2 - F1) / abs(F2 - F1)
    a, b = MAJOR / 2, 1.0
    return [centre + half * complex(a * math.cos(t), b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)]


assert all(abs(abs(p - F1) + abs(p - F2) - MAJOR) < 1e-12 for p in ellipse())

ALT = ("The complex plane with a filled ellipse. Its foci are the points i and 1, marked by dots, and its long axis "
       "runs along the line through them, from the upper left to the lower right. Twenty-four small circles sit on "
       "the boundary of the ellipse, spaced unevenly around it.")


@figure("n7-sptr-numerical-range", size=(2.6, 2.6), aspect="equal", alt=ALT)
def numerical_range(c):
    c.view(-1.2, 2.2, -1.2, 2.2)
    c.segment((-1.15, 0), (2.15, 0), color="muted", width=0.4)
    c.segment((0, -1.15), (0, 2.15), color="muted", width=0.4)
    c.region([(z.real, z.imag) for z in ellipse()], color="accent", edge="accent", width=0.8)
    for p in PTS:
        c.point((p.real, p.imag), hollow=True, r=1.4, color="ink")
    c.point((0, 1), label="i", pos="left", size="scriptsize")
    c.point((1, 0), label="1", pos="below", size="scriptsize")
