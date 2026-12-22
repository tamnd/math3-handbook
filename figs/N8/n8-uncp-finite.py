"""N8, Chapter 11, fig:uncp-finite. The supports of three functions on Z/12Z and of their transforms.

The program computes the transforms of the indicators of {0, 3, 6, 9}, {0, 1} and {0, 1, 2} and checks the sizes 3, 11
and 10 of the supports, the zeros k = 6 and k = 4, 8, and the products 12, 22 and 30.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
N = 12
SETS = ((0, 3, 6, 9), (0, 1), (0, 1, 2))


def support(js):
    fh = [sum(cmath.exp(-2j * PI * j * k / N) for j in js) / N for k in range(N)]
    return tuple(k for k in range(N) if abs(fh[k]) > 1e-9)


SUP = [support(s) for s in SETS]
assert SUP[0] == (0, 4, 8)
assert set(range(N)) - set(SUP[1]) == {6} and set(range(N)) - set(SUP[2]) == {4, 8}
assert [len(s) * len(t) for s, t in zip(SETS, SUP)] == [12, 22, 30]

ALT = ("Three panels, each with two rows of twelve dots for the points 0 to 11 of Z/12Z. Upper rows: the filled dots "
       "are 0, 3, 6, 9; then 0, 1; then 0, 1, 2. Lower rows, for the transforms: the filled dots are 0, 4, 8; then "
       "all but 6; then all but 4 and 8. The products of the numbers of filled dots are 12, 22 and 30.")


@figure("n8-uncp-finite", size=(FULL * 0.95, 1.1), panels=3, alt=ALT)
def finite(*cs):
    for c, s, t in zip(cs, SETS, SUP):
        for y, sup in ((2.6, s), (0, t)):
            c.segment((0, y), (N - 1, y), color="muted", width=0.5)
            for j in range(N):
                c.point((j, y), color="accent" if j in sup else "ink", hollow=j not in sup, r=2.0)
        for j in (0, 3, 6, 9):
            c.label((j, 0), str(j), pos="below", size="scriptsize", gap=4)
        c.label((0, 2.6), "f", pos="left", size="scriptsize", gap=5)
        c.label((0, 0), r"\hat f", pos="left", size="scriptsize", gap=5)
        c.caption = rf"${len(s)} \cdot {len(t)} = {len(s) * len(t)}$"
