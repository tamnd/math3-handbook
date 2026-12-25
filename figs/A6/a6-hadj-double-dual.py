"""A6, Chapter 6, fig:hadj-double-dual. The map ev: A -> A** for A = Z + Z/2.

Top: the elements (k, t) of A with -2 <= k <= 2, in two rows t = 0 and t = 1. Bottom: the points k of A** = Z.
Arrows send (k, 0) and (k, 1) to k; the kernel {(0, 0), (0, 1)} is in the accent colour. The program models A* as the
forms phi_c(k, t) = ck (a form must kill the element (0, 1) of order 2), checks that these are all the additive maps
on a box of A with values in a range of Z, and that ev(k, t) is fixed by its value k at phi_1, so that ev(k, t) = k
under A** = Z.
"""

from itertools import product

from mhb.figlib import FULL, figure

KS = range(-2, 3)


def add(x, y):
    return (x[0] + y[0], (x[1] + y[1]) % 2)


# an additive phi: Z + Z/2 -> Z is fixed by u = phi(1, 0) and v = phi(0, 1), and 2v = phi(0, 0) = 0
forms = [(u, v) for u, v in product(range(-3, 4), repeat=2) if 2 * v == 0]
assert forms == [(u, 0) for u in range(-3, 4)]
for u, v in forms:
    phi = lambda x, u=u, v=v: u * x[0] + v * x[1]
    for x, y in product(product(KS, range(2)), repeat=2):
        assert phi(add(x, y)) == phi(x) + phi(y)


def ev(x):                                           # ev(x)(phi_c) = c * ev(x)(phi_1); keep the value at phi_1
    return x[0]


assert [x for x in product(KS, range(2)) if ev(x) == 0] == [(0, 0), (0, 1)]

ALT = ("Two rows of five dots at the top, the elements (k, 0) and (k, 1) of Z plus Z mod 2 for k from minus 2 to 2. "
       "Below them, one row of five dots, the integers minus 2 to 2, labelled A double star equals Z. Arrows go from "
       "(k, 0) and from (k, 1) to k. The two dots (0, 0) and (0, 1) and their arrows to 0 are in the accent colour, "
       "and a note says that the kernel of ev is (0, 0) and (0, 1).")

DX = 0.85


@figure("a6-hadj-double-dual", size=(FULL, 2.0), alt=ALT)
def double_dual(c):
    for k in KS:
        x = k * DX
        colour = "accent" if k == 0 else "ink"
        for t, y in ((0, 2.0), (1, 1.5)):
            c.point((x, y), color=colour, r=2.0)
            c.arrow((x, y - 0.1), (x, 0.12), color=colour, width=0.5 if t else 0.7, dash="dashed" if t else "solid")
        c.point((x, 0.0), color=colour, r=2.0)
        c.label((x, -0.12), str(k), pos="below", size="scriptsize", color=colour)
    c.label((-2 * DX - 0.3, 2.0), r"t = 0", pos="left", size="scriptsize")
    c.label((-2 * DX - 0.3, 1.5), r"t = 1", pos="left", size="scriptsize")
    c.label((-2 * DX - 0.3, 0.0), r"A^{**} \cong \mathbb{Z}", pos="left", size="scriptsize")
    c.label((2 * DX + 0.35, 1.75), r"A = \mathbb{Z} \oplus \mathbb{Z}/2", pos="right", size="footnotesize")
    c.label((2 * DX + 0.35, 0.85), r"\mathrm{ev}(k, t) = k", pos="right", size="footnotesize")
    c.label((2 * DX + 0.35, 0.3), r"\ker \mathrm{ev} = \{(0, 0), (0, 1)\}", pos="right", size="scriptsize", color="accent")
