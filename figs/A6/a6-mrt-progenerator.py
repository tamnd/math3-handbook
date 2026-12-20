"""A6, Chapter 14, fig:mrt-progenerator. R = M_2(k) as a summand of P^2 for P = R E_11.

Three 2 by 2 grids of matrix places. Left: P = R E_11, the first column, shaded. Middle: P E_12 = R E_22, the second
column, shaded in a second colour; right multiplication by E_12 maps P onto it. Right: both columns shaded, so that
R = R E_11 + R E_22 is P^2 up to isomorphism, and P is a generator. The program works over Q with the matrix units as
a basis. It checks that P has dimension 2, that x -> x E_12 is injective on P with image R E_22, that the two columns
meet in 0 and span R, and reads off the places where each span has a nonzero entry.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j):
    e = np.zeros((2, 2))
    e[i, j] = 1
    return e


def dim(mats):
    return int(np.linalg.matrix_rank(np.array([m.ravel() for m in mats])))


def places(mats):
    return {(k // 2, k % 2) for k in range(4) if any(m.ravel()[k] for m in mats)}


BASIS = [unit(i, j) for i in range(2) for j in range(2)]
P = [a @ unit(0, 0) for a in BASIS]                   # R E_11
PE12 = [p @ unit(0, 1) for p in P]                   # P E_12
RE22 = [a @ unit(1, 1) for a in BASIS]               # R E_22
assert dim(P) == 2 and dim(PE12) == 2                # x -> x E_12 is injective on P
assert dim(PE12 + RE22) == dim(RE22) == 2            # its image is R E_22
assert dim(P + RE22) == 4 == dim(P) + dim(RE22)      # the columns meet in 0 and span R, so R = P (+) P E_12
assert places(P) == {(0, 0), (1, 0)} and places(RE22) == {(0, 1), (1, 1)}

PANELS = [(places(P), set(), r"P = RE_{11}"), (set(), places(RE22), r"PE_{12} = RE_{22} \cong P"),
          (places(P), places(RE22), r"R = RE_{11} \oplus RE_{22} \cong P^2")]

ALT = ("Three 2 by 2 grids of squares. The first, labelled P equal to R E 11, has its first column shaded. The "
       "second, labelled P E 12 equal to R E 22, isomorphic to P, has its second column shaded in a second colour. "
       "The third, labelled R equal to R E 11 plus R E 22, isomorphic to P squared, has both columns shaded, each "
       "in its own colour.")


@figure("a6-mrt-progenerator", size=(FULL, 1.7), alt=ALT)
def progenerator(c):
    w = 0.5
    for k, (first, second, title) in enumerate(PANELS):
        x0 = 2.2 * k
        for i in range(2):
            for j in range(2):
                bx, by = x0 + j * w, (1 - i) * w
                box = [(bx, by), (bx + w, by), (bx + w, by + w), (bx, by + w)]
                if (i, j) in first:
                    c.region(box, color="accent", k=0.6)
                if (i, j) in second:
                    c.region(box, color="muted", k=0.4)
                c.path(box, closed=True, color="muted", width=0.5)
        c.label((x0 + w, -0.25), title, pos="center", size="footnotesize")
