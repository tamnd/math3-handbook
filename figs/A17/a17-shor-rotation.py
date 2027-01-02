"""A17, Chapter 4, fig:shor-rotation. The two rotations of Horn's method for the eigenvalues 3, 1, 0 and the diagonal
(4/3, 4/3, 4/3).

Left: A_0 = diag(3, 1, 0) and the diagonal entries (1, 1) and (2, 2) of R_12(t) A_0 R_12(t)^T for t in [0, pi/2].
Right: A_1 = R_12(t_1) A_0 R_12(t_1)^T with cos^2 t_1 = 5/6, and the entries (1, 1) and (3, 3) of
R_13(t) A_1 R_13(t)^T. The method: the program forms the matrices, checks that the entry (1, 1) of A_1 is 8/3, that
A_1 has the diagonal (8/3, 4/3, 0) and the entry 0 at (1, 3), that t = pi/4 in the second step gives the diagonal
(4/3, 4/3, 4/3), that all matrices have the eigenvalues 3, 1, 0, and that the computed curves agree with the
formula p cos^2 t + q sin^2 t of the text.
"""

import numpy as np

from mhb.figlib import FULL, figure


def rot(n, j, k, t):
    r = np.eye(n)
    r[j, j] = r[k, k] = np.cos(t)
    r[j, k] = -np.sin(t)
    r[k, j] = np.sin(t)
    return r


A0 = np.diag([3.0, 1.0, 0.0])
T1 = np.arccos(np.sqrt(5 / 6))
A1 = rot(3, 0, 1, T1) @ A0 @ rot(3, 0, 1, T1).T
assert np.allclose(np.diag(A1), [8 / 3, 4 / 3, 0]) and abs(A1[0, 2]) < 1e-12
A2 = rot(3, 0, 2, np.pi / 4) @ A1 @ rot(3, 0, 2, np.pi / 4).T
assert np.allclose(np.diag(A2), [4 / 3, 4 / 3, 4 / 3])
for M in (A1, A2):
    assert np.allclose(M, M.T) and np.allclose(np.linalg.eigvalsh(M)[::-1], [3, 1, 0])

TS = np.linspace(0, np.pi / 2, 121)


def entries(A, j, k):
    out = np.array([np.diag(rot(3, j, k, t) @ A @ rot(3, j, k, t).T) for t in TS])
    p, q = A[j, j], A[k, k]
    assert np.allclose(out[:, j], p * np.cos(TS) ** 2 + q * np.sin(TS) ** 2)
    return out


E1 = entries(A0, 0, 1)
E2 = entries(A1, 0, 2)

ALT = ("Two panels with the angle theta from 0 to pi/2 on the horizontal axis. Left: two curves for the rotation in "
       "the coordinates 1 and 2. The entry (1, 1) falls from 3 to 1 and the entry (2, 2) rises from 1 to 3, and a "
       "dot marks the place where the entry (1, 1) is 8/3. A flat line at 0 is the entry (3, 3). Right: the rotation "
       "in the coordinates 1 and 3. The entry (1, 1) falls from 8/3 to 0 and the entry (3, 3) rises from 0 to 8/3; "
       "they cross at 4/3 at theta = pi/4, marked by a dot. A flat line at 4/3 is the entry (2, 2). "
       "The name of its entry stands at the right end of each curve.")


def panel(cv, E, j, k, other, mark_t, mark_v, lab, pos, gap):
    cv.axes(0, 2.05, -0.3, 3.2, xlabel=r"\theta", ylabel="", xticks=[np.pi / 4, np.pi / 2],
            xticklabels=[r"\tfrac{\pi}{4}", r"\tfrac{\pi}{2}"], yticks=[0, 1, 2, 3], origin=(0, -0.3))
    cv.curve(np.c_[TS, E[:, j]], color="accent")
    cv.curve(np.c_[TS, E[:, k]], color="ink")
    cv.curve(np.c_[TS, E[:, other]], color="muted", dash="dashed")
    for i, c in ((j, "accent"), (k, "ink"), (other, "muted")):
        cv.label((TS[-1], E[-1, i]), r"(%d,%d)" % (i + 1, i + 1), pos="right", gap=3, size="footnotesize", color=c)
    cv.point((mark_t, mark_v), lab, pos=pos, gap=gap, size="footnotesize")


@figure("a17-shor-rotation", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def rotation(a, b):
    panel(a, E1, 0, 1, 2, T1, 8 / 3, r"\tfrac83", "above right", 3)
    a.caption = r"$R_{12}(\theta)$ on $\operatorname{diag}(3, 1, 0)$"
    panel(b, E2, 0, 2, 1, np.pi / 4, 4 / 3, r"\tfrac43", "above", 10)
    b.caption = r"$R_{13}(\theta)$ on $A_1$"
