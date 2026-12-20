"""A6, Chapter 14, fig:mrt-opening. Modules over k and modules over M_2(k), matched by M -> M^2 and N -> E_11 N.

Top row: the vector spaces k, k^2, k^3 with their dimensions 1, 2, 3. Bottom row: their column modules M^2 over
M_2(k), of dimensions 2, 4, 6. Arrows go down (M -> M^2) and up (N -> E_11 N). The program builds the module M^2 for
M = k^r as the space k^{2r} on which a matrix A acts by the Kronecker product A (x) I_r, checks that the matrix units
satisfy E_ij E_kl = [j = k] E_il there, that dim M^2 = 2r, and that E_11 has rank r, so that E_11 M^2 has the
dimension of M again.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j, n=2):
    e = np.zeros((n, n))
    e[i, j] = 1
    return e


DIMS = []
for r in (1, 2, 3):
    act = {(i, j): np.kron(unit(i, j), np.eye(r)) for i in range(2) for j in range(2)}
    for (i, j) in act:
        for (k, l) in act:
            want = act[(i, l)] if j == k else np.zeros((2 * r, 2 * r))
            assert np.allclose(act[(i, j)] @ act[(k, l)], want)
    assert np.allclose(act[(0, 0)] + act[(1, 1)], np.eye(2 * r))
    assert np.linalg.matrix_rank(act[(0, 0)]) == r
    DIMS.append((r, 2 * r))
assert DIMS == [(1, 2), (2, 4), (3, 6)]

ALT = ("Two rows of three dots. The top row is labelled k-Mod and has the dots k, k squared and k cubed with the "
       "dimensions 1, 2 and 3. The bottom row is labelled M 2 of k-Mod and has the dots k squared, M 2 of k and "
       "the column module of k cubed, with the dimensions 2, 4 and 6. From each top dot an arrow goes down, marked "
       "M to M squared, and an arrow comes back up, marked N to E 11 N.")

TOP = ["k", "k^2", "k^3"]
BOTTOM = ["k^2", "M_2(k)", "(k^3)^2"]


@figure("a6-mrt-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    c.label((-1.0, 1.2), r"k\text{-}\mathrm{Mod}", pos="center")
    c.label((-1.0, 0.0), r"M_2(k)\text{-}\mathrm{Mod}", pos="center")
    for k, (r, d) in enumerate(DIMS):
        x = 1.6 * k + 0.6
        c.point((x, 1.2), TOP[k], pos="above")
        c.label((x + 0.3, 1.2), rf"({r})", pos="right", size="footnotesize", color="muted")
        c.point((x, 0.0), BOTTOM[k], pos="below", color="accent")
        c.label((x + 0.3, 0.0), rf"({d})", pos="right", size="footnotesize", color="muted")
        c.arrow((x - 0.12, 1.05), (x - 0.12, 0.15), label=r"M \mapsto M^2" if k == 0 else None, pos="left",
                at=0.5)
        c.arrow((x + 0.12, 0.15), (x + 0.12, 1.05), color="accent",
                label=r"N \mapsto E_{11}N" if k == 2 else None, pos="right", at=0.5)
