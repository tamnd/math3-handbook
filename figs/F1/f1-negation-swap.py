"""F1, Chapter 2, fig:quant-negation-swap. The sign not moves to the right past each quantifier and swaps it.

Three lines show not forall x exists y P, then exists x not exists y P, then exists x forall y not P. The program
checks on a small domain that the three lines have the same truth value for every predicate on pairs from {0, 1}.
"""

from itertools import product

from mhb.figlib import WIDE, figure, tint

D = [0, 1]
PAIRS = list(product(D, D))
for bits in product([False, True], repeat=len(PAIRS)):
    P = dict(zip(PAIRS, bits))
    line1 = not all(any(P[x, y] for y in D) for x in D)
    line2 = any(not any(P[x, y] for y in D) for x in D)
    line3 = any(all(not P[x, y] for y in D) for x in D)
    assert line1 == line2 == line3

ALT = ("Three lines stacked from top to bottom. Top: not, for all x, there exists y, P of x and y. Middle: there exists "
       "x, not, there exists y, P. Bottom: there exists x, for all y, not P. Curved arrows show the sign not jumping "
       "over one quantifier at each step, and the quantifier it jumps over is highlighted and changed.")

LINES = [
    [r"\neg", r"\forall x", r"\exists y", r"P(x, y)"],
    [r"\exists x", r"\neg", r"\exists y", r"P(x, y)"],
    [r"\exists x", r"\forall y", r"\neg", r"P(x, y)"],
]
XS = [0, 0.5, 1.0, 1.7]
HOT = [None, 0, 1]                 # the quantifier that changed on each line


@figure("f1-negation-swap", size=(WIDE, 1.6), alt=ALT)
def swap(c):
    for k, line in enumerate(LINES):
        y = -0.6 * k
        for i, tok in enumerate(line):
            if i == HOT[k]:
                c.rounded_rect(XS[i] - 0.19, y - 0.13, XS[i] + 0.19, y + 0.13, 0.05, color="accent", width=0.8,
                               fill=tint("accent", 0.8))
            c.label((XS[i], y), tok, pos="center", size="large", color="accent" if tok == r"\neg" else "ink")
        if k < 2:
            j = k                      # position of the sign on this line
            c.arrow((XS[j] + 0.05, y - 0.15), (XS[j + 1] - 0.03, y - 0.6 + 0.15), color="accent")
            c.text((2.05, y - 0.3), "swap " + (r"$\forall$ to $\exists$" if k == 0 else r"$\exists$ to $\forall$"),
                   pos="right", size="small")
