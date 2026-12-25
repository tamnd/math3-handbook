"""D5, Chapter 7, fig:rsb-mds. Two cubics over F_13 that agree at three points.

The second polynomial is the first plus 2(x - 2)(x - 6)(x - 11). The program checks the common points and the distance.
"""

from mhb.figlib import FULL, figure

P, XS, COMMON = 13, range(1, 13), (2, 6, 11)
F = {x: (x**3 + 3 * x**2 + 1) % P for x in XS}
G = {x: (F[x] + 2 * (x - 2) * (x - 6) * (x - 11)) % P for x in XS}
assert tuple(x for x in XS if F[x] == G[x]) == COMMON
assert sum(F[x] != G[x] for x in XS) == 9

ALT = ("A grid of 12 columns, x = 1 to 12, and 13 rows, the elements 0 to 12. Each column has a filled point for the "
       "first polynomial and a hollow point for the second. In the columns 2, 6 and 11 the two points coincide, and a "
       "circle marks them. In the other 9 columns they are different.")


@figure("d5-rsb-mds", size=(FULL * 0.62, 3.2), alt=ALT)
def draw(c):
    for x in XS:
        c.segment((x, 0), (x, 12), color="light", width=0.5)
        c.label((x, -0.95), str(x), pos="center", size="scriptsize", gap=0, color="muted")
    for y in range(P):
        c.segment((1, y), (12, y), color="light", width=0.5)
        c.label((0.05, y), str(y), pos="center", size="scriptsize", gap=0, color="muted")
    for x in XS:
        if x in COMMON:
            c.circle((x, F[x]), 0.42, color="ink", width=1.0)
        else:
            c.point((x, G[x]), color="ink", r=2.6, hollow=True)
        c.point((x, F[x]), color="accent", r=2.8)
