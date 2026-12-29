"""F10, Chapter 5, fig:etop-products. The product of a family as its set of sections.

The family p: X -> I = {0, 1, 2} has the fibers {a}, {b, c} and {d, e}. The program lists all 5^3 maps s: I -> X,
keeps those with p s = 1_I, and checks that there are 1 * 2 * 2 = 4 of them. Each panel draws one of them.
"""

from itertools import product

from mhb.figlib import FULL, figure

FIBERS = {0: ["a"], 1: ["b", "c"], 2: ["d", "e"]}
P = {x: k for k, v in FIBERS.items() for x in v}
X = sorted(P)
SECTIONS = [s for s in product(X, repeat=3) if all(P[s[i]] == i for i in range(3))]
assert len(X) == 5 and len(SECTIONS) == 1 * 2 * 2 == 4

ALT = ("Four small panels. Each shows three columns of dots over the base points 0, 1, 2: the dot a over 0, b and "
       "c over 1, and d and e over 2. In each panel a colored path joins one dot from each column, and the four "
       "panels show the four such paths.")


def pos(x):
    k = P[x]
    return (float(k), 0.8 + 0.7 * FIBERS[k].index(x))


@figure("f10-etop-products", size=(FULL * 0.85, 1.4), panels=4, alt=ALT)
def products(*cs):
    for c, s in zip(cs, SECTIONS):
        c.view(-0.5, 2.5, -0.65, 2.1)
        for k in FIBERS:
            c.point((float(k), -0.15), label=str(k), pos="below", size="footnotesize")
        c.path([pos(x) for x in s], color="accent", width=1.2)
        for x in X:
            up = FIBERS[P[x]].index(x) == 1
            c.point(pos(x), label=x, pos="above" if up else "below", size="scriptsize",
                    color="accent" if x in s else "muted", r=2.2 if x in s else 1.7)
        c.caption = "$(" + ", ".join(s) + ")$"
