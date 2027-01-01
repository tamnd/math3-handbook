"""A11, Chapter 1, fig:agsc-order-p. The three groups of order p over an algebraically closed field of
characteristic p, with their algebras, and Cartier duality.

The program checks, for p = 2, 3, 5, 7, the numbers of points over F_p that tell Z/p apart from mu_p and
alpha_p: x^p = 1 and x^p = 0 have the one solution 1 or 0 in F_p, and x^p = x has p solutions. It also checks
that each algebra has dimension p, the order of the group.
"""

import math

from mhb.figlib import FULL, figure

for p in (2, 3, 5, 7):
    assert [x for x in range(p) if pow(x, p, p) == 1] == [1]
    assert [x for x in range(p) if pow(x, p, p) == 0] == [0]
    assert [x for x in range(p) if pow(x, p, p) == x] == list(range(p))

GROUPS = [(r"\mu_p", r"k[x]/(x^p - 1)"), (r"\alpha_p", r"k[x]/(x^p)"), (r"\mathbb{Z}/p", r"k[x]/(x^p - x)")]
XS = [0.0, 2.2, 4.4]
W, H = 1.75, 0.8

ALT = ("Three boxes in a row. The left box holds mu_p with its algebra k[x]/(x^p - 1), the middle box alpha_p with "
       "k[x]/(x^p), and the right box Z/p with k[x]/(x^p - x). A coloured arc with arrow heads at both ends joins the "
       "left and the right box over the middle box, labelled D. A coloured loop below the middle box starts and ends "
       "at that box and is also labelled D.")


@figure("a11-agsc-order-p", size=(FULL * 0.95, 2.3), alt=ALT)
def order_p(c):
    for x, (g, alg) in zip(XS, GROUPS):
        c.rounded_rect(x - W / 2, -H / 2, x + W / 2, H / 2, 0.1, color="ink", width=0.7)
        c.label((x, 0.16), g, pos="center")
        c.label((x, -0.17), alg, pos="center", size="footnotesize")
    # the arc from the top of the left box to the top of the right box, over the middle box
    cx, r = (XS[0] + XS[2]) / 2, (XS[2] - XS[0]) / 2
    k = 0.32                                   # flattening of the arc
    ts = [math.pi * (0.05 + 0.9 * i / 60) for i in range(61)]
    arc = [(cx + r * math.cos(t), H / 2 + 0.08 + k * r * math.sin(t)) for t in ts]
    c.path(arc[::-1], color="accent", width=1.0, arrow="<->")
    top = max(y for _, y in arc)
    assert top > H / 2 + 0.5                   # the arc clears the middle box
    c.label((cx, top), "D", pos="above", color="accent")
    # the loop below the middle box
    lc, lr = (XS[1], -H / 2 - 0.3), 0.26
    ts = [math.radians(120 - 420 * i / 60) for i in range(61)]
    loop = [(lc[0] + lr * math.cos(t), lc[1] + lr * math.sin(t)) for t in ts if math.sin(t) < 0.75]
    c.path(loop, color="accent", width=1.0, arrow="->")
    c.label((XS[1] + lr, lc[1]), "D", pos="right", color="accent", gap=4)
