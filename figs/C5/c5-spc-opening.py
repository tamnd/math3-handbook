"""C5, Chapter 9, fig:spc-opening. The karate club of Zachary (examples/C5/data/karate-*.csv): 34 members and 78
ties, drawn by stress majorization of the distances in the graph. A disc is a member who joined the club of the
instructor, a square a member who joined the club of the officer. Accent marks a negative entry of the Fiedler
vector of L, with the sign fixed so that member 1 is negative, and grey a positive entry. The program checks that
the sign places 32 of the 34 members with their club, and that the two others are members 3 and 9."""

import numpy as np

from _spc import from_edges, karate, laplacian, layout, smallest, square
from mhb.figlib import FULL, figure

E, HI = karate()
W = from_edges(34, E)
assert len(E) == 78 and W.sum() == 2 * 78
EV, U = smallest(laplacian(W))
F = U[:, 1] if U[0, 1] < 0 else -U[:, 1]       # member 1 gets a negative entry
assert round(EV[1], 4) == 0.4685
RIGHT = (F < 0) == HI
assert RIGHT.sum() == 32 and list(np.nonzero(~RIGHT)[0] + 1) == [3, 9]
assert all(F[[2, 8]] > 0) and all(HI[[2, 8]])
P = layout(W)
NAMED = {0: "below left", 33: 62, 2: "above", 8: "below"}

ALT = ("A network of 34 dots and squares joined by 78 grey lines, with a dense group on the left around member 1 "
       "and another on the right around member 34. Dots fill most of the left group and squares most of the right "
       "group. All marks on the left are in the accent colour and all marks on the right are grey, except two "
       "grey dots in the middle, members 3 and 9, which carry rings.")


@figure("c5-spc-opening", size=(FULL, 2.8), alt=ALT)
def opening(c):
    for a, b in E:
        c.segment(tuple(P[a]), tuple(P[b]), color="muted", width=0.35)
    for i in (2, 8):
        c.point(tuple(P[i]), color="ink", hollow=True, r=5.2)
    for i, p in enumerate(P):
        col = "accent" if F[i] < 0 else "muted"
        if HI[i]:
            c.point(tuple(p), color=col, r=2.7)
        else:
            square(c, p, 0.0115, col)
    for i, pos in NAMED.items():
        c.label(tuple(P[i]), str(i + 1), pos=pos, size="scriptsize", gap=6 if i == 33 else 4.5, halo=True)
