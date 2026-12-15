"""F2, Chapter 5, fig:fol-isomorphism. The graph G on {a, b, c, d} and an isomorphic copy on {1, 2, 3, 4}, with the
map h.

The program checks that h is a bijection and that (x, y) is an edge of G exactly when (h(x), h(y)) is an edge on the
right, the condition of Definition def:fol-isomorphism for one binary relation symbol.
"""

import math

from mhb.figlib import FULL, figure

E1 = {("a", "b"), ("b", "c"), ("c", "a"), ("d", "a")}
E2 = {(2, 3), (3, 1), (1, 2), (4, 2)}
H = {"a": 2, "b": 3, "c": 1, "d": 4}
assert sorted(H.values()) == [1, 2, 3, 4]
assert all(((x, y) in E1) == ((H[x], H[y]) in E2) for x in H for y in H)

LEFT = {"a": (3.0, 2.2), "b": (4.6, 3.5), "c": (4.6, 0.9), "d": (0.9, 2.2)}
RIGHT = {1: (11.6, 0.9), 2: (10.0, 2.2), 3: (11.6, 3.5), 4: (7.9, 2.2)}
RAD = 0.3

ALT = ("Two directed graphs side by side with an arrow labelled h between them. Left: nodes a, b, c, d with arrows a "
       "to b, b to c, c to a and d to a. Right: nodes 1, 2, 3, 4 with arrows 2 to 3, 3 to 1, 1 to 2 and 4 to 2, placed "
       "so that each node sits where its partner sits on the left. Below the arrow: h sends a to 2, b to 3, c to 1 and "
       "d to 4.")

H_IN = 1.8


def edges(c, pos, es):
    for x, y in sorted(es, key=str):
        (x0, y0), (x1, y1) = pos[x], pos[y]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        c.path([(x0 + (RAD + 0.05) * ux, y0 + (RAD + 0.05) * uy), (x1 - (RAD + 0.08) * ux, y1 - (RAD + 0.08) * uy)],
               color="ink", width=0.6, arrow="->")
    for v, p in pos.items():
        c.circle(p, RAD, color="ink", width=0.5, fill="white")
        c.label(p, str(v), pos="center")


@figure("f2-fol-isomorphism", size=(FULL, H_IN), alt=ALT)
def iso(c):
    W, Hc = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, Hc)
    for x, (px, py) in LEFT.items():
        qx, qy = RIGHT[H[x]]
        assert abs(qx - px - 7.0) < 1e-9 and abs(qy - py) < 1e-9   # the right picture is the left one moved
    edges(c, LEFT, E1)
    edges(c, RIGHT, E2)
    c.arrow((5.3, 2.2), (7.3, 2.2), color="accent", width=0.8)
    c.label((6.3, 2.2), "h", pos="above", color="accent")
    c.label((6.3, 1.5), r"a \mapsto 2", pos="center", size="scriptsize", color="muted")
    c.label((6.3, 1.05), r"b \mapsto 3,\ c \mapsto 1", pos="center", size="scriptsize", color="muted")
    c.label((6.3, 0.6), r"d \mapsto 4", pos="center", size="scriptsize", color="muted")
    c.label((2.0, 3.5), r"\mathfrak{G}", pos="center")
