"""C3, Chapter 5, fig:svdc-perturbation. The singular values of an 8 by 6 matrix A = U diag(sigma) V^T with sigma =
(4, 3.2, 3, 1.5, 0.8, 0.3), where U and V are the Q factors of lcg(48, 11) and lcg(36, 12) as 8 by 6 and 6 by 6
matrices, and of A + E, where E is lcg(48, 13) as an 8 by 6 matrix scaled to ||E||_2 = 0.25. Each sigma_i(A + E) lies
in the interval sigma_i(A) +- 0.25 of thm:svdc-perturbation; the largest change is 0.095. The program also checks
Mirsky's bound in the Frobenius norm and the angles between the singular vectors quoted in the text: v_2 and v_3
turn by 16 to 18 degrees, the others by less than 6, and the span of v_1, v_2, v_3 by 2.5 degrees, below the bound
0.25 / (sigma_3(A + E) - sigma_4(A)) < 0.17 of Wedin's theorem."""

import math

import numpy as np

from _svdc import lcg
from mhb.figlib import WIDE, figure

SIG = np.array([4, 3.2, 3.0, 1.5, 0.8, 0.3])
U, _ = np.linalg.qr(lcg(48, 11).reshape(8, 6))
V, _ = np.linalg.qr(lcg(36, 12).reshape(6, 6))
A = U @ np.diag(SIG) @ V.T
E = lcg(48, 13).reshape(8, 6)
E *= 0.25 / np.linalg.norm(E, 2)
UA, SA, VA = np.linalg.svd(A)
UE, SE, VE = np.linalg.svd(A + E)
D = SE - SA
assert np.allclose(SA, SIG) and np.all(np.abs(D) <= 0.25) and abs(np.max(np.abs(D)) - 0.095) < 1e-3
assert math.sqrt(np.sum(D ** 2)) < 0.16 < 0.39 < np.linalg.norm(E) < 0.40
ANG = [math.degrees(math.acos(min(1.0, abs(VA[i] @ VE[i])))) for i in range(6)]
assert 16 < ANG[1] < 18 and 16 < ANG[2] < 18 and max(ANG[0], ANG[3], ANG[4], ANG[5]) < 6
SIN3 = np.linalg.norm(VA[:3] @ VE[3:].T, 2)
assert 2.4 < math.degrees(math.asin(SIN3)) < 2.5 and SIN3 < 0.25 / (SE[2] - SA[3]) < 0.17

ALT = ("Six vertical grey intervals of half-length 0.25, centred at the singular values 4, 3.2, 3, 1.5, 0.8 and 0.3 "
       "of A, which are marked by black dots, against the index i from 1 to 6. Beside each black dot an accent dot "
       "marks the singular value of A + E; it lies inside the interval, at most 0.095 from the black dot.")


@figure("c3-svdc-perturbation", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def perturbation(c):
    c.axes(0.3, 6.7, 0, 4.6, xlabel="i", ylabel=r"\sigma_i", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4],
           origin=(0.3, 0), zero="0", grid=True, over=0.2)
    for i in range(6):
        x = i + 1
        lo, hi = SA[i] - 0.25, SA[i] + 0.25
        c.segment((x, lo), (x, hi), color="muted", width=2.4)
        c.segment((x - 0.08, lo), (x + 0.08, lo), color="muted", width=0.6)
        c.segment((x - 0.08, hi), (x + 0.08, hi), color="muted", width=0.6)
        c.point((x - 0.13, SA[i]), r=1.5, color="ink")
        c.point((x + 0.13, SE[i]), r=1.5, color="accent")
    c.label((1.25, SE[0]), r"\sigma_1(A + E)", pos="right", size="footnotesize", color="accent", gap=3)
    c.label((0.87, SA[0]), r"\sigma_1(A)", pos="below left", size="footnotesize", gap=3)
    c.label((4.1, 1.75), r"\sigma_4(A) \pm \lVert E \rVert_2", pos="right", size="footnotesize", color="muted",
            gap=3)
