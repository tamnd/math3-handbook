"""A6, Chapter 14, fig:mrt-basic. Three Morita classes and their basic rings, as quivers.

Left: M_2(k) x k has three principal indecomposable modules; the two of M_2(k) are isomorphic and are drawn in one
ring, and an arrow leads to the two vertices of k x k. Middle: T_2(k), and kA_2 with the arrow a from 1 to 2, two
vertices and one arrow. Right: M_3(k) has three isomorphic principal indecomposable modules; one vertex, the class of k.
The program works over Q. It computes the principal indecomposable modules R e for the diagonal units e, compares
them by dimension and by the block in which e lies (modules of different blocks are not isomorphic, since the central
idempotent of a block acts as 1 on one and 0 on the other, and modules of one matrix block are columns), and counts
the classes: 2, 2 and 1. For T_2(k) it checks that T E_11 and T E_22 have dimensions 1 and 2, and that e_1 -> E_22,
e_2 -> E_11, a -> E_12 respects the relations a e_1 = e_2 a = a and e_1 a = a e_2 = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(n, i, j):
    e = np.zeros((n, n))
    e[i, j] = 1
    return e


def block_diag(sizes):
    """A basis of M_{n_1}(Q) x ... as block diagonal matrices, and the diagonal units with their blocks."""
    n, basis, units, at = sum(sizes), [], [], 0
    for b, s in enumerate(sizes):
        for i in range(s):
            for j in range(s):
                basis.append(unit(n, at + i, at + j))
            units.append((unit(n, at + i, at + i), b))
        at += s
    return basis, units


def classes(sizes):
    basis, units = block_diag(sizes)
    seen = set()
    for e, b in units:
        d = np.linalg.matrix_rank(np.array([(a @ e).ravel() for a in basis]))
        assert d == sizes[b]                       # R e is the column of its block
        seen.add((b, d))
    return len(units), len(seen)


assert classes([2, 1]) == (3, 2)                   # M_2(k) x k: basic ring k x k
assert classes([3]) == (3, 1)                      # M_3(k): basic ring k
TRI = [unit(2, 0, 0), unit(2, 0, 1), unit(2, 1, 1)]
dims = [np.linalg.matrix_rank(np.array([(a @ unit(2, i, i)).ravel() for a in TRI])) for i in range(2)]
assert dims == [1, 2]                              # T E_11 and T E_22 differ, so T_2(k) is basic
e1, e2, arr = unit(2, 1, 1), unit(2, 0, 0), unit(2, 0, 1)
assert np.allclose(arr @ e1, arr) and np.allclose(e2 @ arr, arr)
assert not (e1 @ arr).any() and not (arr @ e2).any()
assert np.allclose(e1 @ e1, e1) and np.allclose(e2 @ e2, e2) and not (e1 @ e2).any()

ALT = ("Three panels. Left: three dots, two of them inside one ring labelled M 2 of k and one labelled k, with an "
       "arrow to two dots labelled k times k. Middle: two dots 1 and 2 joined by an arrow a, labelled T 2 of k "
       "isomorphic to k A 2. Right: three dots inside one ring labelled M 3 of k, with an arrow to one dot labelled k.")


@figure("a6-mrt-basic", size=(FULL, 1.9), alt=ALT)
def basic(c):
    c.rounded_rect(-0.15, 0.85, 0.75, 1.35, 0.2, color="muted", width=0.5)
    c.point((0.1, 1.1), color="accent")
    c.point((0.5, 1.1), color="accent")
    c.point((1.1, 1.1))
    c.label((0.3, 1.35), r"M_2(k)", pos="above", size="footnotesize")
    c.label((1.1, 1.35), "k", pos="above", size="footnotesize")
    c.arrow((0.55, 0.8), (0.55, 0.35), color="muted", width=0.5)
    c.point((0.3, 0.1), color="accent")
    c.point((0.9, 0.1))
    c.label((0.6, -0.15), r"k \times k", pos="below", size="footnotesize")
    c.point((2.3, 0.6), "1", pos="below", color="accent")
    c.point((3.3, 0.6), "2", pos="below", color="accent")
    c.arrow((2.4, 0.6), (3.2, 0.6), label="a", pos="above", at=0.5)
    c.label((2.8, 1.35), r"T_2(k) \cong kA_2", pos="above", size="footnotesize")
    c.rounded_rect(4.3, 0.85, 5.3, 1.35, 0.2, color="muted", width=0.5)
    for x in (4.5, 4.8, 5.1):
        c.point((x, 1.1), color="accent")
    c.label((4.8, 1.35), r"M_3(k)", pos="above", size="footnotesize")
    c.arrow((4.8, 0.8), (4.8, 0.35), color="muted", width=0.5)
    c.point((4.8, 0.1), color="accent")
    c.label((4.8, -0.15), "k", pos="below", size="footnotesize")
