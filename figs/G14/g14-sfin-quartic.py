"""G14, Chapter 4, fig:sfin-quartic. The exponents that forms of degree m on 3-space give on the rational quartic curve.

The program adds m numbers from 0, 1, 3, 4 in all ways and checks that only the exponent 2 for m = 1 is missing.
"""

from itertools import combinations_with_replacement

from mhb.figlib import FULL, figure

A = (0, 1, 3, 4)
SUMS = {m: {sum(c) for c in combinations_with_replacement(A, m)} for m in range(1, 8)}
MISSING = {m: sorted(set(range(4 * m + 1)) - SUMS[m]) for m in SUMS}
assert MISSING[1] == [2] and all(MISSING[m] == [] for m in SUMS if m >= 2)

ALT = ("Three rows of dots over the exponents 0 to 12. The row m = 1 has the places 0 to 4, and the place 2 is an empty "
       "ring. The row m = 2 has filled dots at 0 to 8, and the row m = 3 has filled dots at 0 to 12.")


@figure("g14-sfin-quartic", size=(FULL, 1.75), alt=ALT)
def quartic(c):
    for k, m in enumerate((1, 2, 3)):
        y = -1.05 * k
        c.label((-0.8, y), f"m = {m}", pos="left", size="small")
        c.segment((0, y), (4 * m, y), color="light", width=0.8)
        for e in range(4 * m + 1):
            if e in SUMS[m]:
                c.point((e, y), color="series1", r=2.8)
            else:
                c.point((e, y), color="series2", hollow=True, r=4.2)
                c.label((e, y + 0.12), "s^2t^2", pos="above", color="series2", size="small")
    for e in range(13):
        c.label((e, -2.35), str(e), pos="below", size="footnotesize", color="muted")
    c.label((-0.8, -2.35), "e", pos="below left", size="small", color="muted")
