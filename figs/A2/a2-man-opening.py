"""A2, Chapter 13, fig:man-opening. The Gershgorin discs of a 6 by 6 complex matrix and its eigenvalues.

The disc number i has the centre a_ii and the radius R_i, the sum of |a_ij| over j != i. The discs 1 and 2 meet, the
discs 3 and 4 meet, and the discs 5 and 6 stand apart, so the union has four parts. The program checks that the parts
hold 2, 2, 1 and 1 eigenvalues, as the Gershgorin theorem says, and that every eigenvalue lies in the union.
"""

import numpy as np

from mhb.figlib import FILL, FULL, figure, style, tint

A = np.array([
    [5.0, 0.6, 0.2, 0.0, 0.3, 0.0],
    [0.6, 4.0 + 2.0j, 0.5, 0.0, 0.0, 0.2],
    [0.0, 0.3, -1.0 + 1.0j, 0.8, 0.0, 0.0],
    [0.2, 0.0, 0.7, -2.0 - 1.0j, 0.3, 0.0],
    [0.0, 0.0, 0.0, 0.4, 1.5 - 2.5j, 0.3],
    [0.1, 0.0, 0.0, 0.0, 0.5, -3.5 + 3.0j]])
C = np.diag(A)
R = np.abs(A).sum(axis=1) - np.abs(C)
EIG = np.linalg.eigvals(A)
GROUPS = [[0, 1], [2, 3], [4], [5]]
ANGLE = [-45, 45, 135, 225, -45, 45]          # where the name of each disc sits on its rim
POS = ["below right", "above right", "above left", "below left", "below right", "above right"]


def meet(i, j):
    return abs(C[i] - C[j]) <= R[i] + R[j]


assert meet(0, 1) and meet(2, 3)
assert not any(meet(i, j) for g in GROUPS for h in GROUPS if g != h for i in g for j in h)
for g in GROUPS:
    inside = [z for z in EIG if any(abs(z - C[i]) <= R[i] for i in g)]
    assert len(inside) == len(g)

ALT = ("The complex plane with six shaded discs. Two overlapping discs sit on the right near 5 and 4 + 2i, two "
       "overlapping discs on the left near -1 + i and -2 - i, one disc near 1.5 - 2.5i and one near -3.5 + 3i. Each "
       "disc has a small cross at its centre, and the six eigenvalues are dots: two in the right pair, two in the left "
       "pair, and one in each of the other two discs.")


@figure("a2-man-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    c.axes(-5, 6.6, -3.6, 4.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
           xticks=[-4, -2, 2], yticks=[-2, 2, 4], halo=True)  # no ticks at 4 and 6: the disc D_1 covers them
    shades = [0.78, 0.86, 0.9, 0.9]
    for g, k in zip(GROUPS, shades, strict=True):
        for i in g:
            c.circle((C[i].real, C[i].imag), R[i], fill=tint("accent", k), color=None, layer=FILL)
            c.circle((C[i].real, C[i].imag), R[i], color="accent", width=style.CONSTR)
    for i in range(6):
        x, y = C[i].real, C[i].imag
        c.segment((x - 0.12, y - 0.12), (x + 0.12, y + 0.12), color="muted", width=style.CTRL)
        c.segment((x - 0.12, y + 0.12), (x + 0.12, y - 0.12), color="muted", width=style.CTRL)
        t = np.radians(ANGLE[i])
        c.label((x + R[i] * np.cos(t), y + R[i] * np.sin(t)), f"D_{i + 1}", pos=POS[i], size="footnotesize")
    for z in EIG:
        c.point((z.real, z.imag), color="ink", r=1.9)
