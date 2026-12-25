"""A7, Chapter 11, fig:rlr-map. The results of the chapter about a regular local ring.

Boxes with an arrow both ways are equivalent to regularity, the others follow from it, and the two dashed boxes are the
theorems without proof. The program checks the numbers behind two of the boxes for d = 1, 2, 3: the layers of a polynomial
ring in d variables add up to the lengths binom(n + d - 1, d), and the layer of degree 1 has dimension d.
"""

from math import comb

from mhb.figlib import WIDE, figure, tint

for d in (1, 2, 3):
    layer = [comb(i + d - 1, d - 1) for i in range(12)]
    assert layer[1] == d and all(sum(layer[:n]) == comb(n + d - 1, d) for n in range(1, 12))

ALT = ("A box in the middle, marked dim A = edim A, with arrows to eight boxes around it. Arrows both ways lead to the "
       "polynomial ring gr(A), to the completion, to the rank of J(a), and to discrete valuation rings for d = 1. Arrows "
       "one way lead to integral domains, to regular quotients, and to two dashed boxes, for Serre's theorem and for the "
       "theorem of Auslander and Buchsbaum.")
X, Y = (1.15, 4.0, 6.85), (2.6, 1.3, 0.0)
W, H = 2.2, 0.62
# column, row, math, words, both ways, dashed
BOX = [(0, 0, r"\operatorname{gr}_{\mathfrak{m}}(A) \cong k[X_1, \dots, X_d]", None, True, False),
       (1, 0, None, "integral domain", False, False),
       (2, 0, r"A/(x_1, \dots, x_i) \text{ regular}", None, False, False),
       (0, 1, r"\hat A \text{ regular}", None, True, False),
       (2, 1, r"\operatorname{rank} J(a) = n - d", None, True, False),
       (0, 2, r"A_{\mathfrak{p}} \text{ regular}", "Serre", False, True),
       (1, 2, r"\text{DVR, if } d = 1", None, True, False),
       (2, 2, None, "Auslander, Buchsbaum", False, True)]


@figure("a7-rlr-map", size=(WIDE, 2.7), alt=ALT)
def chapter_map(c):
    def box(x, y, **kw):
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.1, **kw)

    box(X[1], Y[1], color="accent", width=1.3)
    c.label((X[1], Y[1]), r"\dim A = \operatorname{edim} A", pos="center", size="footnotesize")
    for i, j, math, words, both, dashed in BOX:
        x, y = X[i], Y[j]
        box(x, y, color="muted" if dashed else tint("accent", 0.35), width=0.7, dash="dashed" if dashed else "solid")
        if dashed:
            c.label((x, y + 0.13), math or r"\text{unique factorization}", pos="center", size="footnotesize")
            c.text((x, y - 0.15), words, pos="center", size="scriptsize", color="muted")
        elif math:
            c.label((x, y), math, pos="center", size="footnotesize")
        else:
            c.text((x, y), words, pos="center", size="footnotesize")
        sx, sy = i - 1, 1 - j                         # the side of the middle box where the arrow starts
        p = (X[1] + sx * (W / 2 + 0.05), Y[1] + sy * (H / 2 + 0.05) * (1 if sx == 0 else 0.7))
        q = (x - sx * (W / 2 + 0.05), y - sy * (H / 2 + 0.05) * (1 if sx == 0 else 0.7))
        c.path([p, q], color="accent", width=0.7, arrow="<->" if both else "->")
