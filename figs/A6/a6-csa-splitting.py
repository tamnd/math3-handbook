"""A6, Chapter 13, fig:csa-splitting. The images of 1, i, j, ij under H (x)_R C = M_2(C).

The map sends 1 to the identity, i to I = diag(i, -i), j to J = [[0, 1], [-1, 0]] and ij to
IJ = [[0, i], [i, 0]]. The program checks I^2 = J^2 = -1, IJ = -JI, (IJ)^2 = -1 (the table of (-1, -1)_R), that the
fourth matrix is the product IJ, and that the four matrices are linearly independent over C (the 4 by 4 matrix of
their entries has rank 4), so they are a basis of M_2(C). The labels are the matrices that the program checks.
"""

import numpy as np

from mhb.figlib import FULL, figure

ONE = np.eye(2, dtype=complex)
I = np.array([[1j, 0], [0, -1j]])
J = np.array([[0, 1], [-1, 0]], dtype=complex)
IJ = I @ J
assert np.allclose(IJ, [[0, 1j], [1j, 0]])
assert np.allclose(I @ I, -ONE) and np.allclose(J @ J, -ONE) and np.allclose(IJ @ IJ, -ONE)
assert np.allclose(I @ J, -(J @ I))
assert np.linalg.matrix_rank(np.array([m.flatten() for m in (ONE, I, J, IJ)])) == 4

TEX = {
    "1": r"\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}",
    "i": r"\begin{bmatrix} i & 0 \\ 0 & -i \end{bmatrix}",
    "j": r"\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}",
    "ij": r"\begin{bmatrix} 0 & i \\ i & 0 \end{bmatrix}",
}
MATS = {"1": ONE, "i": I, "j": J, "ij": IJ}
SQUARE = {"1": "+1", "i": "-1", "j": "-1", "ij": "-1"}
for k, m in MATS.items():                     # the label text and the square agree with the matrices
    assert np.allclose(m @ m, int(SQUARE[k]) * ONE)
    rows = TEX[k].split(r"\begin{bmatrix}")[1].split(r"\end{bmatrix}")[0].split(r"\\")
    ents = [[complex(e.strip().replace("i", "j") if "i" in e else e.strip()) if e.strip() not in ("i", "-i")
             else (1j if e.strip() == "i" else -1j) for e in r.split("&")] for r in rows]
    assert np.allclose(np.array(ents), m)

ALT = ("Four columns. Each has a basis element of H on top, an arrow down, and its image, a 2 by 2 complex matrix. "
       "1 goes to the identity matrix. i goes to the diagonal matrix with entries i and minus i. j goes to the "
       "matrix with rows 0, 1 and minus 1, 0. ij goes to the matrix with rows 0, i and i, 0. Under each matrix its "
       "square is written: plus 1 for the first, minus 1 for the other three.")


@figure("a6-csa-splitting", size=(FULL, 1.6), alt=ALT)
def splitting(c):
    for k, name in enumerate(("1", "i", "j", "ij")):
        x = 1.9 * k
        c.label((x, 1.0), name, pos="center")
        c.arrow((x, 0.82), (x, 0.5), color="muted", width=0.5)
        c.label((x, 0.0), TEX[name], pos="center", size="footnotesize", box=(1.3, 0.8))
        c.label((x, -0.65), rf"(\cdot)^2 = {SQUARE[name]}", pos="center", size="scriptsize", color="accent")
