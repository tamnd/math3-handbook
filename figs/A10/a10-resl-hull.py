"""A10, Chapter 3, fig:resl-hull. The injective hull of Z/2, the Pruefer group Z(2^infinity), as a chain of groups H_k.

H_k has the multiples of 1/2^k modulo 1. The program checks for k up to 4 that each nonzero element has 1/2 as a
multiple, so that every nonzero subgroup contains H_1, and that each element of H_k is twice an element of H_{k+1}.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

HALF = Fraction(1, 2)
H = {k: [Fraction(a, 2**k) for a in range(2**k)] for k in range(1, 6)}
for k in range(1, 5):
    assert all(any(m * h % 1 == HALF for m in range(1, 2**k)) for h in H[k] if h)
    assert all(any(2 * g % 1 == h for g in H[k + 1]) for h in H[k])

ALT = ("Four copies of the interval from 0 to 1, one above the other, with the end 1 hollow since it is the same point as "
       "0. From the bottom they show the groups H 1 to H 4, with 2, 4, 8 and 16 dots at equal distances. The dots at 0 "
       "and at one half are colored on each level.")

S, D = 5.0, 0.52


@figure("a10-resl-hull", size=(FULL, 2.4), alt=ALT)
def hull(c):
    for k in range(1, 5):
        y = (k - 1) * D
        c.segment((0, y), (S, y), color="muted", width=0.5)
        c.label((-0.4, y), f"H_{k}", pos="center")
        c.label((S + 0.3, y), rf"\cong \mathbb{{Z}}/{2**k}", pos="right", gap=0)
        for h in H[k]:
            on = h in (0, HALF)
            c.point((S * float(h), y), r=2.8 if on else 1.7, color="accent" if on else "ink")
        c.point((S, y), hollow=True, r=2.0, color="muted")
    c.label((S / 2, 4 * D - 0.1), r"\vdots", pos="center")
    for h, t in ((0.0, "0"), (0.25, r"\tfrac14"), (0.5, r"\tfrac12"), (0.75, r"\tfrac34"), (1.0, "1")):
        c.label((S * h, -0.32), t, pos="center", color="muted")
