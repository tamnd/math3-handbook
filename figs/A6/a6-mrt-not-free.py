"""A6, Chapter 14, fig:mrt-not-free. The equivalence M -> M^2 from k-Mod to M_2(k)-Mod on dimensions.

A number line of dimensions over k from 0 to 8. Top row: the free k-modules k^r, r = 1, ..., 4, at r. Bottom row:
their images (k^r)^2 at 2r; the free M_2(k)-modules have dimensions 4, 8, ..., and the images at 4 and 8 are ringed.
Arrows join r to 2r. The program builds (k^r)^2 as k^{2r} with A acting by A (x) I_r, checks its dimension 2r, and
decides freeness by the rule of the text: a free M_2(k)-module of rank s has dimension 4s. It also checks that for
even r the module is free: the map M_2(k)^{r/2} -> (k^r)^2 that sends 1 of copy t to x_t = (e_{2t}, e_{2t+1}) has an
invertible matrix in the bases of the matrix units and of k^{2r}.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j):
    e = np.zeros((2, 2))
    e[i, j] = 1
    return e


UNITS = [unit(i, j) for i in range(2) for j in range(2)]
IMAGES = {}
for r in (1, 2, 3, 4):
    act = [np.kron(u, np.eye(r)) for u in UNITS]
    dim = act[0].shape[0]
    assert dim == 2 * r
    free = dim % 4 == 0
    if free:                                       # M_2(k)^{r/2} -> (k^r)^2 sends 1 of copy t to x_t
        cols = []
        for t in range(r // 2):
            x = np.zeros(2 * r)
            x[2 * t] = 1                               # e_{2t} in the first half
            x[r + 2 * t + 1] = 1                       # e_{2t+1} in the second half
            cols += [a @ x for a in act]               # the images of the basis E_ij of copy t
        m = np.array(cols).T
        assert m.shape == (2 * r, 2 * r) and np.linalg.matrix_rank(m) == 2 * r   # an isomorphism
    IMAGES[r] = (dim, free)
assert IMAGES == {1: (2, False), 2: (4, True), 3: (6, False), 4: (8, True)}

ALT = ("A horizontal axis of dimensions from 0 to 8. Above it, dots at 1, 2, 3 and 4 labelled k, k squared, k cubed "
       "and k to the 4. Below it, dots at 2, 4, 6 and 8 for their images; the dots at 4 and 8 are ringed in the "
       "accent colour because these modules are free, and arrows join each r above to 2 r below.")

NAMES = {1: "k", 2: "k^2", 3: "k^3", 4: "k^4"}


@figure("a6-mrt-not-free", size=(FULL, 1.8), alt=ALT)
def not_free(c):
    s = 0.6
    c.segment((0, 0.6), (8 * s, 0.6), color="muted", width=0.5)
    for d in range(9):
        c.tick((d * s, 0.6))
        c.label((d * s, 0.6), str(d), pos="below", size="scriptsize", color="muted")
    for r, (dim, free) in IMAGES.items():
        c.point((r * s, 1.4), NAMES[r], pos="above")
        col = "accent" if free else "ink"
        c.point((dim * s, -0.2), color=col)
        c.label((dim * s, -0.34), rf"({NAMES[r]})^2", pos="below", color=col, size="footnotesize")
        if free:
            c.circle((dim * s, -0.2), 0.12, color="accent", width=0.8)
        c.arrow((r * s, 1.3), (dim * s, -0.06), color="muted", width=0.5)
