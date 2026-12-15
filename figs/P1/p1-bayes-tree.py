"""P1, Chapter 2, fig:cp-bayes-tree. The screening test as a tree.

The first level splits by D, "the person has the disease", with P(D) = 0.02. The second level splits by T, "the test
is positive", with P(T | D) = 0.95 and P(T | D^c) = 0.05. Each leaf carries the product along its path. The two leaves
with T are in the accent colour. The program checks the leaves, that they add up to 1, and that Bayes's rule gives
19/68.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure, style, tint

pD, pTD, pTN = Fr(2, 100), Fr(95, 100), Fr(5, 100)
LEAVES = [pD * pTD, pD * (1 - pTD), (1 - pD) * pTN, (1 - pD) * (1 - pTN)]
assert LEAVES == [Fr(19, 1000), Fr(1, 1000), Fr(49, 1000), Fr(931, 1000)] and sum(LEAVES) == 1
assert LEAVES[0] / (LEAVES[0] + LEAVES[2]) == Fr(19, 68)

ALT = ("A tree drawn from left to right. From the root two branches: D with 0.02 and D complement with 0.98. From D "
       "two branches: T with 0.95, leaf 0.019, and T complement with 0.05, leaf 0.001. From D complement two "
       "branches: T with 0.05, leaf 0.049, and T complement with 0.95, leaf 0.931. The two leaves with T are "
       "highlighted.")


def node(c, p, text, accent=False):
    w, h = 0.95, 0.42
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08,
                   color="accent" if accent else "ink", width=style.CURVE if accent else style.VECTOR,
                   fill=tint("accent", 0.85) if accent else "white")
    c.label(p, text, pos="center", size="footnotesize")


@figure("p1-bayes-tree", size=(4.5, 2.3), alt=ALT)
def tree(c):
    root, d, n = (0, 0), (2.2, 1.1), (2.2, -1.1)
    leaves = [(4.6, 1.65), (4.6, 0.55), (4.6, -0.55), (4.6, -1.65)]
    c.point(root)
    for q, lab, p in ((d, r"0.02", "above left"), (n, r"0.98", "below left")):
        c.segment(root, (q[0] - 0.48, q[1]))
        c.label(((root[0] + q[0]) / 2 - 0.2, q[1] / 2), lab, pos=p, size="footnotesize")
    node(c, d, "D")
    node(c, n, "D^c")
    probs = ["0.95", "0.05", "0.05", "0.95"]
    names = ["T", "T^c", "T", "T^c"]
    vals = ["0.019", "0.001", "0.049", "0.931"]
    for i, leaf in enumerate(leaves):
        parent = d if i < 2 else n
        c.segment((parent[0] + 0.48, parent[1]), (leaf[0] - 0.48, leaf[1]))
        mid = ((parent[0] + leaf[0]) / 2, (parent[1] + leaf[1]) / 2)
        c.label(mid, probs[i], pos="above" if i % 2 == 0 else "below", size="footnotesize")
        node(c, leaf, names[i], accent=(i % 2 == 0))
        c.label((leaf[0] + 0.55, leaf[1]), vals[i], pos="right", size="footnotesize",
                color="accent" if i % 2 == 0 else "ink")
