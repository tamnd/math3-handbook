"""A8, Chapter 1, fig:rgal-d4-square. The group D_4 acting on the square, and its eight matrices.

The vertices 0, 1, 2, 3 are at (1, 0), (0, 1), (-1, 0) and (0, -1). The rotation r through 90 degrees and the
reflection s in the horizontal axis have the matrices of the text. The program checks r^4 = s^2 = I and
s r s^{-1} = r^{-1}, that the eight products r^k and r^k s are distinct and map the vertices to the vertices, that
each r^k s fixes a line through 0 (one of the four axes drawn), and that the traces are 2 at 1, -2 at r^2 and 0 at the
other six elements.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = np.array([[0, -1], [1, 0]])
S = np.array([[1, 0], [0, -1]])
I2 = np.eye(2, dtype=int)
VERTS = [np.array(v) for v in ((1, 0), (0, 1), (-1, 0), (0, -1))]
ROT = [np.linalg.matrix_power(R, k) for k in range(4)]
REF = [m @ S for m in ROT]
NAMES = ["1", "r", "r^2", "r^3", "s", "rs", "r^2s", "r^3s"]
AXES = [(1, 0), (1, 1), (0, 1), (1, -1)]

assert (np.linalg.matrix_power(R, 4) == I2).all() and (S @ S == I2).all()
assert (S @ R @ np.linalg.inv(S).round().astype(int) == np.linalg.matrix_power(R, 3)).all()
assert len({m.tobytes() for m in ROT + REF}) == 8
for m in ROT + REF:
    assert sorted(tuple(m @ v) for v in VERTS) == sorted(tuple(v) for v in VERTS)
for m, a in zip(REF, AXES):
    assert (m @ np.array(a) == np.array(a)).all()
assert [int(np.trace(m)) for m in ROT + REF] == [2, 0, -2, 0, 0, 0, 0, 0]

ALT = ("Left: a square with corners 0, 1, 2, 3 at the right, top, left and bottom, and its four mirror lines dashed: "
       "the horizontal and vertical axes and the two diagonal lines. Right: eight two by two matrices in two rows. "
       "Top: 1, r, r squared, r cubed. Bottom: s, r s, r squared s, r cubed s.")


def tex(m):
    return (r"\begin{pmatrix} " + f"{m[0, 0]} & {m[0, 1]}" + r" \\ " + f"{m[1, 0]} & {m[1, 1]}"
            + r" \end{pmatrix}")


@figure("a8-rgal-d4-square", size=(FULL, 1.9), alt=ALT)
def d4_square(c):
    rad = 1.4
    for a in AXES:
        u = np.array(a, float) / np.linalg.norm(a)
        c.segment(-1.35 * rad * u, 1.35 * rad * u, color="muted", width=0.5, dash="dashed")
    pts = [rad * v for v in VERTS]
    c.polygon(pts, color="ink", width=0.8)
    for k, p in enumerate(pts):
        c.point(p, str(k), pos=[-45, 45, 135, 225][k], size="footnotesize")
    for k, (name, m) in enumerate(zip(NAMES, ROT + REF)):
        x, y = 3.9 + 2.3 * (k % 4), 0.95 - 2.0 * (k // 4)
        c.label((x, y + 0.65), name, pos="center", size="footnotesize")
        c.label((x, y - 0.05), tex(m), pos="center", size="footnotesize", box=(1.45, 0.8))
