"""G7, Chapter 7, fig:bzt-hilbert. The Hilbert functions of the twisted cubic and of a plane cubic with their polynomials.

For the twisted cubic the program counts the monomials s^(3m - i) t^i that come from forms of degree m. For a plane cubic
the value is dim S_m - dim S_(m - 3).
"""

from itertools import combinations_with_replacement
from math import comb

from mhb.figlib import FULL, figure, style

MS = range(6)
TWISTED = [len({sum(c) for c in combinations_with_replacement(range(4), m)}) for m in MS]
PLANE = [comb(m + 2, 2) - (comb(m - 1, 2) if m >= 3 else 0) for m in MS]
assert TWISTED == [3 * m + 1 for m in MS]
assert PLANE == [1] + [3 * m for m in MS if m]

ALT = ("Values over m = 0 to 5. Filled dots 1, 4, 7, 10, 13, 16 on a line, and hollow dots 1, 3, 6, 9, 12, 15. The "
       "hollow dots lie on a lower parallel dashed line through the origin, except the first, which goes round the "
       "filled dot at height 1.")


@figure("g7-bzt-hilbert", size=(FULL * 0.56, 2.5), alt=ALT, aspect="auto")
def hilbert(c):
    c.view(-0.6, 6.3, -2.0, 18.6)
    c.axes(0, 5.5, 0, 16.5, xlabel="m", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[5, 10, 15], over=0.25)
    c.segment((0, 1), (5.3, 16.9), color="accent", width=0.8)
    c.segment((0, 0), (5.3, 15.9), color="ink", width=0.8, dash="dashed")
    c.point((0, 1), color="ink", hollow=True, r=3.6)
    for m in MS:
        c.point((m, TWISTED[m]), color="accent", r=2.0)
        if m:
            c.point((m, PLANE[m]), color="ink", hollow=True, r=2.0)
    c.label((3.6, 11.8), "3m + 1", pos="above left", color="accent", gap=5)
    c.label((3.6, 10.8), "3m", pos="below right", gap=5)
