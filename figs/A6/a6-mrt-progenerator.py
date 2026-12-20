"""A6, Chapter 14, fig:mrt-progenerator. Two-sided ideals ReR drawn as sets of matrix places.

Three 2 by 2 grids. Left: M_2(k) with e = E_11; all four places are shaded, as E_i1 E_11 E_1j = E_ij. Middle: T_2(k)
with e = E_11; the places (1,1) and (1,2) are shaded. Right: T_2(k) with e = E_22; the places (1,2) and (2,2) are
shaded. The place (2,1) of T_2(k) is crossed out. The program computes each ideal as the span of the products a e b
over a basis of the ring, by the rank of a matrix over Q, and reads off the places where the span has a nonzero entry.
It checks that the span has dimension 4, 2, 2, and that the places are as drawn.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j):
    e = np.zeros((2, 2))
    e[i, j] = 1
    return e


FULLRING = [unit(i, j) for i in range(2) for j in range(2)]
TRI = [unit(0, 0), unit(0, 1), unit(1, 1)]


def ideal(basis, e):
    prods = np.array([(a @ e @ b).ravel() for a in basis for b in basis])
    places = {(k // 2, k % 2) for k in range(4) if prods[:, k].any()}
    return np.linalg.matrix_rank(prods), places


CASES = [(FULLRING, unit(0, 0), r"M_2(k),\ e = E_{11}"), (TRI, unit(0, 0), r"T_2(k),\ e = E_{11}"),
         (TRI, unit(1, 1), r"T_2(k),\ e = E_{22}")]
RESULTS = [ideal(b, e) for b, e, _ in CASES]
assert RESULTS[0] == (4, {(0, 0), (0, 1), (1, 0), (1, 1)})
assert RESULTS[1] == (2, {(0, 0), (0, 1)})
assert RESULTS[2] == (2, {(0, 1), (1, 1)})
for (dim, places) in RESULTS:                   # each span is spanned by the units at its places
    assert dim == len(places)

ALT = ("Three 2 by 2 grids of squares. The first, labelled M 2 of k with e equal to E 11, has all four squares shaded. "
       "The second, labelled T 2 of k with e equal to E 11, has the two squares of the first row shaded. The third, "
       "labelled T 2 of k with e equal to E 22, has the two squares of the second column shaded. In the second and "
       "third grids the lower left square is crossed out.")


@figure("a6-mrt-progenerator", size=(FULL, 1.7), alt=ALT)
def progenerator(c):
    w = 0.5
    for k, ((basis, _, title), (_, places)) in enumerate(zip(CASES, RESULTS)):
        x0 = 2.0 * k
        for i in range(2):
            for j in range(2):
                bx, by = x0 + j * w, (1 - i) * w
                box = [(bx, by), (bx + w, by), (bx + w, by + w), (bx, by + w)]
                if (i, j) in places:
                    c.region(box, color="accent", k=0.6)
                c.path(box, closed=True, color="muted", width=0.5)
                if basis is TRI and (i, j) == (1, 0):
                    c.segment((bx + 0.1, by + 0.1), (bx + w - 0.1, by + w - 0.1), color="muted", width=0.5)
                    c.segment((bx + 0.1, by + w - 0.1), (bx + w - 0.1, by + 0.1), color="muted", width=0.5)
        c.label((x0 + w, -0.25), title, pos="center", size="footnotesize")
