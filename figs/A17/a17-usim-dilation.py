"""A17, Chapter 1, fig:usim-dilation. A contraction as a corner of a unitary matrix.

Panel (a) shows the block form of the Halmos matrix U = [[A, D_{A^*}], [D_A, -A^*]] of a contraction A, with
D_A = (I - A^*A)^{1/2}, and the corner A shaded. The program checks for a random 3 x 3 contraction that U is unitary
and that its corner is A. Panel (b) is the case of the number A = 3/5: U = [[3/5, 4/5], [4/5, -3/5]] is the
reflection in the line at the angle alpha with cos(2 alpha) = 3/5. It takes e_1 to (3/5, 4/5), and the first
coordinate of U e_1 is the corner 3/5.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint


def psd_sqrt(M):
    w, V = np.linalg.eigh(M)
    return (V * np.sqrt(np.clip(w, 0, None))) @ V.conj().T


rng = np.random.default_rng(11)
A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
A /= 1.1 * np.linalg.norm(A, 2)
I3 = np.eye(3)
U = np.block([[A, psd_sqrt(I3 - A @ A.conj().T)], [psd_sqrt(I3 - A.conj().T @ A), -A.conj().T]])
assert np.allclose(U.conj().T @ U, np.eye(6)) and np.allclose(U[:3, :3], A)

U1 = np.array([[3, 4], [4, -3]]) / 5
assert np.allclose(U1.T @ U1, np.eye(2))
alpha = np.arctan2(4, 3) / 2
R = np.array([[np.cos(2 * alpha), np.sin(2 * alpha)], [np.sin(2 * alpha), -np.cos(2 * alpha)]])
assert np.allclose(R, U1)
u = U1 @ np.array([1.0, 0.0])
assert np.allclose(u, [0.6, 0.8])

ALT = ("Left: a square split into four blocks, labelled A, D sub A star, D sub A and minus A star; the upper left "
       "block A is shaded. Right: the unit circle with the vectors e 1 and U e 1 = (3/5, 4/5), the mirror line "
       "between them, and a dashed drop from U e 1 to the point 3/5 on the horizontal axis.")


@figure("a17-usim-dilation", size=(FULL, 2.6), panels=2, alt=ALT)
def dilation(a, b):
    a.view(-0.2, 2.2, -0.2, 2.2)
    a.polygon([(0, 1), (1, 1), (1, 2), (0, 2)], fill=tint("accent", 0.7))
    for sq in ([(0, 1), (1, 1), (1, 2), (0, 2)], [(1, 1), (2, 1), (2, 2), (1, 2)], [(0, 0), (1, 0), (1, 1), (0, 1)],
               [(1, 0), (2, 0), (2, 1), (1, 1)]):
        a.path(sq, closed=True, color="ink", width=style.CTRL)
    a.label((0.5, 1.5), r"A", pos="center")
    a.label((1.5, 1.5), r"D_{A^*}", pos="center")
    a.label((0.5, 0.5), r"D_A", pos="center")
    a.label((1.5, 0.5), r"-A^*", pos="center")
    a.caption = r"the matrix $U$ of size $2n$"

    b.view(-1.2, 1.2, -1.2, 1.2)
    t = np.linspace(0, 2 * np.pi, 200)
    b.path(list(zip(np.cos(t), np.sin(t))), closed=True, color="muted", width=style.CTRL)
    b.line((0, 0), (np.cos(alpha), np.sin(alpha)), color="muted", width=style.CONSTR, dash="dashed")
    b.arrow((0, 0), (1, 0), color="ink", label=r"e_1", pos="right")
    b.arrow((0, 0), tuple(u), color="accent", label=r"Ue_1", pos="above")
    b.segment(tuple(u), (0.6, 0), color="ink", width=style.CONSTR, dash="dashed")
    b.point((0.6, 0), r"\tfrac35", pos="below left", r=1.6)
    b.caption = r"$A = \tfrac35$: $U$ is a reflection"
