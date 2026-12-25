"""A9, Chapter 7, fig:rsys-heights-g2. The Hasse diagram of the positive roots of G_2 by height.

The program finds the positive roots in the basis of the simple roots by reflections with the integers
<alpha_1, alpha_2> = -1 and <alpha_2, alpha_1> = -3, checks the heights 1, 1, 2, 3, 4, 5, and draws an edge for each
pair of positive roots whose difference is a simple root.
"""

from mhb.figlib import figure

A = [[2, -1], [-3, 2]]            # A[j][i] = <alpha_j, alpha_i>
found = [(1, 0), (0, 1)]
for b in found:
    for i in range(2):
        n = sum(b[j] * A[j][i] for j in range(2))
        r = tuple(b[k] - (n if k == i else 0) for k in range(2))
        if r not in found:
            found.append(r)
POS = sorted((r for r in found if min(r) >= 0), key=lambda r: (sum(r), -r[0]))
assert len(found) == 12 and [sum(r) for r in POS] == [1, 1, 2, 3, 4, 5]
EDGES = [(b, tuple(b[k] + (k == i) for k in range(2)), i + 1) for b in POS for i in range(2)
         if tuple(b[k] + (k == i) for k in range(2)) in POS]
assert EDGES == [((1, 0), (1, 1), 2), ((0, 1), (1, 1), 1), ((1, 1), (2, 1), 1), ((2, 1), (3, 1), 1),
                 ((3, 1), (3, 2), 2)]
AT = {r: (0.0, 0.62 * sum(r)) for r in POS}
AT[(1, 0)], AT[(0, 1)] = (-0.55, 0.62), (0.55, 0.62)

ALT = ("The Hasse diagram of the six positive roots of G_2, with the heights 1 to 5 on the left. At height 1 are alpha_1 "
       "and alpha_2. Both are joined to alpha_1 + alpha_2 at height 2, by lines labeled alpha_2 and alpha_1. Above it "
       "are, in a chain, 2 alpha_1 + alpha_2, 3 alpha_1 + alpha_2 and 3 alpha_1 + 2 alpha_2 at the heights 3, 4 and 5, "
       "by lines labeled alpha_1, alpha_1 and alpha_2.")


def name(r):
    return " + ".join((str(k) if k > 1 else "") + rf"\alpha_{i + 1}" for i, k in enumerate(r) if k)


@figure("a9-rsys-heights-g2", size=(2.9, 2.9), alt=ALT)
def heights_g2(c):
    c.view(-1.75, 1.75, 0.3, 3.35)
    for p, q, i in EDGES:
        c.segment(AT[p], AT[q], color="ink", width=0.8, dash="solid")
        m = ((AT[p][0] + AT[q][0]) / 2, (AT[p][1] + AT[q][1]) / 2)
        c.label(m, rf"\alpha_{i}", pos=180 if AT[p][0] < 0.1 else 0, color="accent", size="footnotesize", gap=3.5)
    for r in POS:
        c.point(AT[r], name(r), pos=0 if r != (1, 0) else 180, r=2.0, gap=5)
    for h in range(1, 6):
        c.label((-1.6, 0.62 * h), str(h), pos="center", color="muted")
