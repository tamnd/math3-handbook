"""C3, Chapter 6, fig:ept-field. (a) The matrix A with rows (1, 2) and (0, 3). Its field of values is the closed
elliptical disc with foci 1 and 3, minor axis 2 and major axis 2 sqrt(2): the boundary points from the rotation
method satisfy (u - 2)^2 / 2 + v^2 = 1 to 10^{-12}, and the program draws them with x^H A x for 400 random unit
vectors x in C^2 from lcg, which all lie inside. (b) The 8 by 8 matrix R = lcg(64, 31) * 2 / sqrt(8). The boundary
of W(R) from 180 directions is a convex curve with the eight eigenvalues inside. The numerical abscissa is 0.548,
the largest real part of an eigenvalue is 0.427, the numerical radius is 0.723 and ||R||_2 = 0.954."""

import math

import numpy as np

from _arn import lcg
from _ept import field_boundary, lcg_matrix
from mhb.figlib import WIDE, figure

A = np.array([[1.0, 2], [0, 3]])
BA = field_boundary(A, 180)
assert max(abs((p.real - 2) ** 2 / 2 + p.imag ** 2 - 1) for p in BA) < 1e-12
RND = lcg(1600, 7).reshape(400, 4)
SAMPLE = []
for r in RND:
    x = np.array([r[0] + 1j * r[1], r[2] + 1j * r[3]])
    x /= np.linalg.norm(x)
    z = complex(x.conj() @ A @ x)
    assert (z.real - 2) ** 2 / 2 + z.imag ** 2 <= 1 + 1e-12
    SAMPLE.append(z)

R = lcg_matrix(8, 8, 31) * 2 / math.sqrt(8)
BR = field_boundary(R, 180)
EV = np.linalg.eigvals(R)


def inside(poly, z):
    """z is inside the convex polygon poly, listed counterclockwise."""
    for p, q in zip(poly, poly[1:] + poly[:1]):
        if ((q - p).conjugate() * (z - p)).imag < 0:
            return False
    return True


for p, q, s in zip(BR, BR[1:] + BR[:1], BR[2:] + BR[:2]):
    assert ((q - p).conjugate() * (s - q)).imag >= -1e-12
assert all(inside(BR, z) for z in EV)
OMEGA = max(p.real for p in BR)
assert abs(OMEGA - np.linalg.eigvalsh((R + R.T) / 2).max()) < 1e-12 and abs(OMEGA - 0.548) < 5e-4
assert abs(EV.real.max() - 0.427) < 5e-4
assert abs(max(abs(p) for p in BR) - 0.723) < 1e-3 and abs(np.linalg.norm(R, 2) - 0.954) < 5e-4

ALT = ("Two panels. (a) An accent ellipse centred at 2 with half-axes 1.41 along the real axis and 1 up. The "
       "eigenvalues 1 and 3 are black dots at its foci, and 400 grey dots, values x^H A x for random unit "
       "vectors, fill it. (b) A rounded convex accent curve, the boundary of the field of values of a random 8 by "
       "8 matrix, with its eight eigenvalues inside as black dots. A dashed vertical line at 0.548 touches the "
       "curve on its right side, to the right of the rightmost eigenvalues at 0.427.")


@figure("c3-ept-field", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def field(a, b):
    a.axes(0.3, 3.7, -1.25, 1.25, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2, 3],
           yticks=[-1, 1], origin=(0.3, -1.25), zero="", grid=False, over=0.2)
    for z in SAMPLE:
        a.point((z.real, z.imag), r=0.4, color="muted")
    a.path([(p.real, p.imag) for p in BA + BA[:1]], color="accent", width=1.0)
    for lam in (1, 3):
        a.point((lam, 0), r=1.2, color="ink")
    b.axes(-0.8, 0.8, -0.8, 0.8, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-0.4, 0.4],
           yticks=[-0.5, 0.5], origin=(0, 0), zero="", grid=False, over=0.1)
    b.path([(p.real, p.imag) for p in BR + BR[:1]], color="accent", width=1.0)
    b.segment((OMEGA, -0.75), (OMEGA, 0.75), color="muted", width=0.6, dash="dashed")
    b.label((OMEGA, -0.75), r"\omega(R)", pos="right", size="scriptsize")
    for z in EV:
        b.point((z.real, z.imag), r=1.1, color="ink")
