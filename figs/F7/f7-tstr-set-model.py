"""F7, Chapter 13, fig:tstr-set-model. A dependent type in the set model, and a member of its product.

The type A has three members, and over each member a the set B(a) has SIZES[a] points, drawn as a column. The member g
of the product picks the point PICK[a] in each column, and the figure draws it as a path through the columns
(def:tstr-set-model, eq:tstr-pi). The program checks that each pick is a point of its column and that the product has
2 * 3 * 2 = 12 members, the number the figure prints.
"""

from math import prod

from mhb.figlib import FULL, figure, tint

SIZES = [2, 3, 2]
PICK = [1, 0, 1]
COUNT = prod(SIZES)
assert all(0 <= p < n for p, n in zip(PICK, SIZES)) and COUNT == 12

H = 2.2
XS = [0.9, 2.0, 3.1]
Y0, DY = 0.75, 0.38
ALT = ("Three points a1, a2, a3 on a base line labelled A. Over each point stands a column, the set B(a): two points over "
       "a1, three over a2 and two over a3. A path g goes through one point of each column. To the right: the product "
       "Pi x : A. B has 2 times 3 times 2 = 12 members.")


@figure("f7-tstr-set-model", size=(FULL, H), alt=ALT)
def set_model(c):
    c.view(0, FULL, 0, H)
    c.rounded_rect(0.55, 0.1, 3.45, 0.42, 0.08, color="muted", width=0.5)
    c.label((0.32, 0.26), "A", pos="center", size="scriptsize")
    pts = []
    for k, (x, n, p) in enumerate(zip(XS, SIZES, PICK)):
        c.point((x, 0.26), color="ink")
        c.label((x + 0.08, 0.26), f"a_{k + 1}", pos="right", size="scriptsize")
        top = Y0 + (n - 1) * DY
        c.rounded_rect(x - 0.2, Y0 - 0.17, x + 0.2, top + 0.17, 0.08, color="series1", width=0.5,
                       fill=tint("series1", 0.9))
        c.segment((x, 0.42), (x, Y0 - 0.17), color="muted", width=0.4, dash="dotted")
        for i in range(n):
            c.point((x, Y0 + i * DY), color="ink")
        c.label((x, 2.0), f"B(a_{k + 1})", pos="center", size="scriptsize", color="series1")
        pts.append((x, Y0 + p * DY))
    c.path(pts, color="series2", width=1.2)
    c.label((XS[2] + 0.28, pts[2][1]), "g", pos="right", size="scriptsize", color="series2")
    c.label((4.4, 1.2), r"|\Pi x{:}A.B| = " + r" \cdot ".join(map(str, SIZES)) + f" = {COUNT}", pos="center",
            size="scriptsize")
