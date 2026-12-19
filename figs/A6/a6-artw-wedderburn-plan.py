"""A6, Chapter 11, fig:artw-wedderburn-plan. The four steps of the proof of Wedderburn's theorem.

A simple left Artinian ring R has a minimal left ideal L. Then R is isomorphic to L^n as a left module, End_R(R) is
R^op, and End_R(L^n) is M_n(E) with E = End_R(L), so R is isomorphic to M_n(E^op). The program checks the steps on
R = M_2(Q): the first column L is a left ideal, R is the direct sum of the two columns, both columns are isomorphic
to L, and right multiplication by a matrix is a module map, which composes in the opposite order.
"""

from fractions import Fraction as Q
from itertools import product

from mhb.figlib import FULL, figure


def mul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


VALS = [Q(v) for v in (-1, 0, 1, 2)]
MATS = [[[a, b], [c, d]] for a, b, c, d in product(VALS, repeat=4)]
COL = [[[r[0], 0] for r in x] for x in MATS]
assert all(mul(r, x)[i][1] == 0 for r in MATS[::7] for x in COL[::5] for i in range(2))
assert all(mul(x, [[1, 0], [0, 0]]) == [[x[0][0], 0], [x[1][0], 0]] for x in MATS)
SWAP = [[0, 1], [1, 0]]
assert all(mul(mul(x, [[1, 0], [0, 0]]), SWAP) == [[0, x[0][0]], [0, x[1][0]]] for x in MATS)
A, B = MATS[37], MATS[201]
assert all(mul(mul(x, A), B) == mul(x, mul(A, B)) for x in MATS[::11])

STEPS = [r"L \subseteq R \text{ minimal}", r"R \cong L^n", r"\operatorname{End}_R(R) \cong R^{\mathrm{op}}",
         r"\operatorname{End}_R(L^n) \cong M_n(E)", r"R \cong M_n(E^{\mathrm{op}})"]

ALT = ("Five boxes in a row joined by arrows. They read: L is a minimal left ideal of R; R is isomorphic to L to the "
       "n; End R of R is isomorphic to R op; End R of L to the n is isomorphic to M n of E; R is isomorphic to M n of "
       "E op. The last box is in the accent colour.")


@figure("a6-artw-wedderburn-plan", size=(FULL, 1.3), alt=ALT)
def plan(c):
    w, gap = 2.1, 0.45
    for i, t in enumerate(STEPS):
        x0 = i * (w + gap)
        col = "accent" if i == len(STEPS) - 1 else "ink"
        c.rounded_rect(x0, 0, x0 + w, 0.8, 0.12, color=col, width=0.6)
        c.label((x0 + w / 2, 0.4), t, pos="center", size="scriptsize", color=col)
        if i:
            c.arrow((x0 - gap + 0.05, 0.4), (x0 - 0.05, 0.4), color="muted")
