"""N15, Chapter 5, fig:dbar-spaces. The spaces H_1, H_2, H_3 with the operators T, S and the adjoint of T.

The program checks the relations of the picture for matrices with S T = 0.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

T = np.array([[1.0, 2.0], [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]])
S = np.array([[0.0, 0.0, 1.0, 1.0], [0.0, 0.0, 0.0, 3.0]])
assert np.allclose(S @ T, 0)
KER = np.eye(4)[:, :2]
PERP = np.eye(4)[:, 2:]
assert np.allclose(S @ KER, 0) and np.linalg.matrix_rank(S @ PERP) == 2
assert np.allclose(T.T @ PERP, 0) and np.linalg.matrix_rank(T) < KER.shape[1]

ALT = ("Three rectangles from left to right with the names H_1, H_2 and H_3. The middle one has two parts. The lower "
       "part is ker S and contains a smaller rectangle, ran T. The upper part is the orthogonal complement of ker S. "
       "An arrow T goes from H_1 to ran T. An arrow T* goes from the upper part to the point 0 of H_1. An arrow S goes "
       "from the lower part to the point 0 of H_3, and a second arrow S goes from the upper part into H_3.")


@figure("n15-dbar-spaces", size=(WIDE * 0.9, 2.0), aspect="auto", alt=ALT)
def spaces(c):
    c.view(-0.1, 10.1, -0.15, 3.75)
    c.rounded_rect(0, 0, 2, 3.2, 0.12, color="ink", width=0.9)
    c.rounded_rect(3.4, 0, 6.7, 3.2, 0.12, color=None, fill=tint("accent", 0.9), layer=1)
    c.path([(3.4, 2.15), (6.7, 2.15), (6.7, 3.08), (6.58, 3.2), (3.52, 3.2), (3.4, 3.08)], color=None, fill="white",
           closed=True, layer=1)
    c.rounded_rect(3.4, 0, 6.7, 3.2, 0.12, color="ink", width=0.9)
    c.path([(3.4, 2.15), (6.7, 2.15)], color="ink", width=0.9)
    c.rounded_rect(3.75, 0.25, 5.45, 1.15, 0.12, color="accent", width=0.9, fill=tint("accent", 0.72), layer=1)
    c.rounded_rect(8.1, 0, 10, 3.2, 0.12, color="ink", width=0.9)
    for x, s in ((1, "H_1"), (5.05, "H_2"), (9.05, "H_3")):
        c.label((x, 3.2), s, pos="above", gap=3)
    c.label((4.6, 0.7), r"\operatorname{ran} T", pos="center")
    c.label((4.6, 1.65), r"\ker S", pos="center")
    c.label((5.05, 2.68), r"(\ker S)^\perp", pos="center")
    c.arrow((1.2, 0.7), (3.72, 0.7), color="accent", width=1.1)
    c.label((2.7, 0.7), "T", pos="above", color="accent")
    c.point((0.9, 2.68), "0", pos="left")
    c.arrow((3.35, 2.68), (1.05, 2.68), width=1.0)
    c.label((2.7, 2.68), "T^*", pos="above")
    c.point((9.1, 1.65), "0", pos="right")
    c.arrow((6.2, 1.65), (8.95, 1.65), width=1.0)
    c.label((7.4, 1.65), "S", pos="above")
    c.arrow((6.75, 2.68), (8.7, 2.68), width=1.0)
    c.label((7.4, 2.68), "S", pos="above")
