"""F11, Chapter 12, fig:hlea-nerve. The nondegenerate simplices of the nerve of Z/2 in dimensions 0 to 3.

The edge from i to j carries j - i modulo 2: solid for 1, dashed for 0. Below each simplex stands the number of all
simplices of the dimension. The program counts the simplices of the nerve from the definition: families of elements
f_ij with f_ij + f_jk = f_ik, and it checks that the drawn labels are the only family with no 0 on the chain.
"""

from itertools import combinations, product

import numpy as np

from mhb.figlib import figure


def simplices(n):
    pairs = list(combinations(range(n + 1), 2))
    out = []
    for v in product((0, 1), repeat=len(pairs)):
        f = dict(zip(pairs, v))
        if all((f[i, j] + f[j, k]) % 2 == f[i, k] for i, j, k in combinations(range(n + 1), 3)):
            out.append(f)
    return out


COUNT = []
DRAWN = []
for n in range(4):
    s = simplices(n)
    COUNT.append(len(s))
    good = [f for f in s if all(f[i, i + 1] == 1 for i in range(n))]
    assert good == [{(i, j): (j - i) % 2 for i, j in combinations(range(n + 1), 2)}]
    DRAWN.append(good[0])
assert COUNT == [1, 2, 4, 8]

W, H = 5.1, 1.85
P = [
    [(0.4, 0.95)],
    [(1.1, 0.95), (1.95, 0.95)],
    [(2.45, 0.6), (2.95, 1.45), (3.45, 0.6)],
    [(3.95, 0.8), (4.3, 1.55), (4.55, 0.5), (4.95, 1.05)],
]
SIDE = [["above"], ["above", "above"], ["left", "above", "right"], ["left", "above", "below", "right"]]
MID = [0.4, 1.525, 2.95, 4.43]
ALT = ("Four simplices in a row. A point 0. An edge from 0 to 1, solid. A triangle with the vertices 0, 1, 2, where the "
       "edges 01 and 12 are solid and the edge 02 is dashed. A tetrahedron with the vertices 0, 1, 2, 3, where the edges "
       "01, 12, 23 and 03 are solid and the edges 02 and 13 are dashed. Below them the numbers 1, 2, 4 and 8.")


@figure("f11-hlea-nerve", size=(W, H), alt=ALT)
def nerve(c):
    c.view(0, W, 0, H)
    for n in range(4):
        pts = [np.array(p) for p in P[n]]
        for (i, j), v in DRAWN[n].items():
            d = (pts[j] - pts[i]) / np.linalg.norm(pts[j] - pts[i])
            c.path([pts[i] + 0.06 * d, pts[j] - 0.06 * d], color="accent" if v else "muted",
                   width=1.1 if v else 0.8, dash="solid" if v else "dashed", arrow="->")
        for i, p in enumerate(pts):
            c.point(p, str(i), pos=SIDE[n][i], size="scriptsize")
        c.label((MID[n], 0.12), str(COUNT[n]), pos="center", size="footnotesize")
