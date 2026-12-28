"""D9, Chapter 3, fig:dsen-interlacing. The eigenvalues of Huang's matrix A_3 and of its principal submatrix B on the
points 1, 3, 2, 6, 4 of the path. Checked with numpy: A_3 has -sqrt 3 and sqrt 3, each four times; B has the
eigenvalues -sqrt 3, -1, 0, 1, sqrt 3; lambda_1(B) >= lambda_4(A_3) = sqrt 3; and the vector z of the text, supported
on the path, has A_3 z = sqrt 3 z."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import numpy as np  # noqa: E402


def signed(n):
    if n == 1:
        return np.array([[0, 1], [1, 0]])
    a, eye = signed(n - 1), np.eye(2 ** (n - 1), dtype=int)
    return np.block([[a, eye], [eye, -a]])


A = signed(3)
PATH = [1, 3, 2, 6, 4]
B = A[np.ix_(PATH, PATH)]
assert (B == np.array([[0, 1, 0, 0, 0], [1, 0, -1, 0, 0], [0, -1, 0, 1, 0], [0, 0, 1, 0, -1],
                       [0, 0, 0, -1, 0]])).all()
R3 = np.sqrt(3)
EA = np.linalg.eigvalsh(A)[::-1]
EB = np.linalg.eigvalsh(B)[::-1]
assert np.allclose(EA, [R3] * 4 + [-R3] * 4)
assert np.allclose(EB, [R3, 1, 0, -1, -R3])
assert EB[0] >= EA[3] - 1e-12
Z = np.zeros(8)
Z[PATH] = [0.5, R3 / 2, -1, -R3 / 2, 0.5]
assert np.allclose(B @ Z[PATH], R3 * Z[PATH]) and np.allclose(A @ Z, R3 * Z)

ALT = ("Two horizontal number lines from minus 2 to 2. The upper line, marked A 3, has two dots, at minus root 3 and "
       "at root 3, each marked four times. The lower line, marked B, has five dots, at minus root 3, minus 1, 0, 1 "
       "and root 3. A dotted vertical line joins the dots at root 3 on the two lines.")


@figure("d9-dsen-interlacing", size=(4.25, 1.6), aspect="auto", alt=ALT)
def draw(c):
    for y, vals, name in ((1.0, sorted(set(np.round(EA, 9))), "A_3"), (0.0, EB, "B")):
        c.number_line(-2, 2, step=1, y=y, halo=True)
        c.label((-2.55, y), name, pos="left")
        for v in vals:
            c.point((float(v), y), r=2.4, color="accent")
    for v in (-R3, R3):
        c.label((float(v), 1.0), r"\times 4", pos="above", size="footnotesize", color="accent")
    c.segment((R3, 0.0), (R3, 1.0), color="muted", width=style.CTRL, dash="dotted")
    c.label((R3, 0.0), r"\sqrt{3}", pos="above right", size="footnotesize")
