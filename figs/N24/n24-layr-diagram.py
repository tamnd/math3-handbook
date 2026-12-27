"""N24, Chapter 5, fig:layr-diagram. The four problems and their operators.

The numbers in the picture are the dimensions of the null spaces. The program computes them for the ellipse with the half
axes 2 and 1 from the matrices of the trapezoid rule with 48 nodes.
"""

import numpy as np

from mhb.figlib import FULL, figure

_T = 2 * np.pi * np.arange(48) / 48
_p = -2 / 48 / (5 - 3 * np.cos(_T[:, None] + _T[None, :]))         # K in the parameter
_v = np.hypot(2 * np.sin(_T), np.cos(_T))
_q = _p * _v[None, :] / _v[:, None]                                # K' = K^T with the weights ds
NULL = {}
for _name, _m in (("K", _p), ("K'", _q)):
    for _s in (-0.5, 0.5):
        NULL[_name, _s] = int((np.linalg.svd(_m + _s * np.eye(48), compute_uv=False) < 1e-10).sum())
assert NULL == {("K", -0.5): 0, ("K'", -0.5): 0, ("K", 0.5): 1, ("K'", 0.5): 1}

ALT = ("Four boxes in two rows. First row: Dirichlet inside with the operator K - 1/2, and Neumann outside with the operator "
       "K' - 1/2, joined by a line with the word transposed and the dimension 0. Second row: Dirichlet outside with K + 1/2, and "
       "Neumann inside with K' + 1/2, joined by a line with the same word and the dimension 1.")
W, H, GAP, STEP = 3.6, 1.25, 2.7, 1.9


@figure("n24-layr-diagram", size=(FULL * 0.9, 2.2), alt=ALT)
def diagram(c):
    rows = ((-0.5, "-", "Dirichlet inside", "Neumann outside"), (0.5, "+", "Dirichlet outside", "Neumann inside"))
    for i, (s, sign, left, right) in enumerate(rows):
        y = -i * STEP
        for x, name, words in ((0, "K", left), (W + GAP, "K'", right)):
            c.rounded_rect(x, y - H / 2, x + W, y + H / 2, 0.12, color="ink", width=0.8)
            c.text((x + W / 2, y + 0.28), words, size="footnotesize")
            c.label((x + W / 2, y - 0.27), name + " " + sign + r" \tfrac12", pos="center", color="accent")
        assert NULL["K", s] == NULL["K'", s] == i
        c.segment((W, y), (W + GAP, y), color="ink", width=0.8)
        c.text((W + GAP / 2, y), "transposed", pos="above", size="scriptsize", gap=3)
        c.label((W + GAP / 2, y), rf"\dim = {i}", pos="below", size="scriptsize", gap=3)
