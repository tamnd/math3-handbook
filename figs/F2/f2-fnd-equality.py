"""F2, Chapter 6, fig:fnd-equality. The rule of equality elimination as the change of one leaf of a term tree. The
formula phi is f(x) . y = e, with the leaf x marked. Its instance phi[y/x] is the premise and phi[z/x] the conclusion
of the step from y = z. The leaf y that is not marked in phi does not change.
"""

import math

from mhb.figlib import FULL, figure

ALT = ("Three trees of the same shape side by side. Each has the root =, with the children a product node and the "
       "constant e; the product node has the children f and y, and f has one leaf. In the first tree, the formula phi, "
       "the leaf under f is x, in colour. In the second, phi with y for x, it is y; in the third, phi with z for x, it "
       "is z, in colour. A dashed arrow from the first tree to the second is labelled y for x. A solid arrow from the "
       "second tree to the third is labelled y equals z, equality elimination. The leaf y under the product node is "
       "the same in all three trees.")

H_IN = 1.52
NODES = [("=", (0, 0)), (r"\cdot", (-0.75, -0.75)), ("e", (0.75, -0.75)), ("f", (-1.3, -1.5)), ("y", (-0.2, -1.5))]
EDGES = [(0, 1), (0, 2), (1, 3), (1, 4), (3, 5)]
LEAF = (-1.3, -2.25)


def tree(c, x, y, leaf, title, hl):
    pts = [p for _, p in NODES] + [LEAF]
    for i, j in EDGES:
        (ax, ay), (bx, by) = pts[i], pts[j]
        d = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / d, (by - ay) / d
        c.path([(x + ax + 0.22 * ux, y + ay + 0.22 * uy), (x + bx - 0.22 * ux, y + by - 0.22 * uy)], color="muted",
               width=0.6)
    for t, (px, py) in NODES:
        c.label((x + px, y + py), t, pos="center", size="small")
    c.label((x + LEAF[0], y + LEAF[1]), leaf, pos="center", size="small", color="accent" if hl else "ink")
    c.label((x - 0.25, y + 0.62), title, pos="center", size="small")


@figure("f2-fnd-equality", size=(FULL, H_IN), alt=ALT)
def equality(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = H - 0.9
    xs = [W / 6 + 0.3, W / 2 + 0.3, 5 * W / 6 + 0.3]
    tree(c, xs[0], y, "x", r"\varphi\text{: } f(x) \cdot y = e", True)
    tree(c, xs[1], y, "y", r"\varphi[y/x]\text{: } f(y) \cdot y = e", False)
    tree(c, xs[2], y, "z", r"\varphi[z/x]\text{: } f(z) \cdot y = e", True)
    ya = y - 2.25
    c.arrow((xs[0] + 0.3, ya), (xs[1] - 1.7, ya), color="muted", dash="dashed", label=r"[y/x]", pos="above", at=0.5)
    c.arrow((xs[1] + 0.3, ya), (xs[2] - 1.7, ya), color="accent", label=r"y = z,\ {=}\mathrm{E}", pos="above", at=0.5)
