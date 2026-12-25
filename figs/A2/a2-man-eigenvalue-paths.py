"""A2, Chapter 13, fig:man-eigenvalue-paths. The eigenvalues of D + tR stay in the discs while t runs from 0 to 1.

A = D + R is a complex 4 x 4 matrix with diagonal D = diag(0, 1.8, 4.5 + 1.2i, 1.5 - 2.5i). Its Gershgorin discs
(shaded) form a group of two overlapping discs and two single discs. For t from 0 to 1 the program follows the
eigenvalues of A(t) = D + tR; they start at the centres (hollow dots) and end at the eigenvalues of A (filled dots).
The discs of A(t) have radii t r_i, so they lie in the discs of A, and no path can leave its group. Two paths in
the group of two run close to the real axis, nearly meet near t = 0.95 and turn away from it, one up and one
down. The program checks that every
eigenvalue on every path lies in the union of the discs of A and that each group holds as many eigenvalues as discs.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, style, tint

D = np.diag([0, 1.8, 4.5 + 1.2j, 1.5 - 2.5j])
R = np.array([[0, 0.95, 0.05, 0.05],
              [-0.95, 0, 0.05, 0.05j],
              [0.3, 0.3j, 0, 0.3],
              [0.2j, 0.2, 0.3, 0]])
CENTRES = np.diag(D)
RADII = np.abs(R).sum(axis=1)
assert np.allclose(RADII, [1.05, 1.05, 0.9, 0.7])
GROUPS = [[0, 1], [2], [3]]

TS = np.linspace(0, 1, 401)
paths = [list(CENTRES)]
for t in TS[1:]:
    ev = np.linalg.eigvals(D + t * R)
    prev = paths[-1]
    best = min(itertools.permutations(range(4)), key=lambda p: sum(abs(ev[p[i]] - prev[i]) for i in range(4)))
    paths.append([ev[best[i]] for i in range(4)])
PATHS = np.array(paths).T                    # PATHS[i] is the path that starts at d_i


def group_of(z):
    return [g for g, rows in enumerate(GROUPS) if any(abs(z - CENTRES[i]) <= RADII[i] + 1e-12 for i in rows)]


for k in range(len(TS)):
    counts = [0, 0, 0]
    for i in range(4):
        gs = group_of(PATHS[i][k])
        assert len(gs) == 1
        counts[gs[0]] += 1
    assert counts == [2, 1, 1]
END = PATHS[:, -1]
assert min(abs(END[0].imag), abs(END[1].imag)) > 0.25 and END[0].imag * END[1].imag < 0
assert abs(END[0] - END[1].conjugate()) < 0.05
MEET = TS[next(k for k in range(len(TS)) if abs(PATHS[0][k].imag) > 0.05)]
assert 0.93 < MEET < 0.96

ALT = ("Four discs in the complex plane, drawn as circles: two overlapping discs centred at 0 and 1.8 on the real "
       "axis, a disc at 4.5 + 1.2i and a disc at 1.5 - 2.5i. From each centre a curve runs to an eigenvalue. The "
       "curves from 0 and 1.8 move towards each other along the real axis, nearly meet near 0.9 and turn up and down "
       "as an almost conjugate pair. The other two curves are short and stay inside their own discs.")


@figure("a2-man-eigenvalue-paths", size=(FULL, 2.6), alt=ALT)
def eigenvalue_paths(c):
    c.axes(-1.5, 6, -3.5, 2.5, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[0, 2, 4],
           yticks=[-2, 0, 2], over=0.3)
    for z, r in zip(CENTRES, RADII, strict=True):
        c.circle((z.real, z.imag), r, fill=tint("accent", 12), color="accent", width=style.CONSTR)
    for i in range(4):
        c.polyline([(z.real, z.imag) for z in PATHS[i]], color="ink", width=style.CURVE)
        c.point((CENTRES[i].real, CENTRES[i].imag), color="ink", hollow=True, r=1.8)
        c.point((END[i].real, END[i].imag), color="accent", r=2.0)
    c.label((0, -1.05), "D_1", pos="below left", size="footnotesize")
    c.label((1.8, -1.05), "D_2", pos="below right", size="footnotesize")
    c.label((4.5 + 0.64, 1.2 + 0.64), "D_3", pos="above right", size="footnotesize")
    c.label((1.5 + 0.5, -2.5 - 0.5), "D_4", pos="below right", size="footnotesize")
