"""F10, Chapter 5, fig:etop-classifier. The square that defines a classifying map, and one example in sets.

In sets, X = {1, 2, 3, 4}, A = {1, 3}, and the classifying map sends the points of A to top and the others to bottom.
The program checks that the inverse image of top under chi is A, and that among the 16 maps X -> {top, bot} exactly
one has this inverse image.
"""

from itertools import product

from mhb.figlib import FULL, figure

X = [1, 2, 3, 4]
A = {1, 3}
CHI = {x: x in A for x in X}
assert {x for x in X if CHI[x]} == A
assert sum(1 for v in product((True, False), repeat=4) if {x for x, b in zip(X, v) if b} == A) == 1

ALT = ("Two panels. In the first, a square: A at the top left with an arrow to 1 at the top right, a downward arrow m "
       "from A to X, a downward arrow top from 1 to Omega, and an arrow chi m from X to Omega at the bottom. In the "
       "second, four dots 1 to 4 in a column on the left, of which 1 and 3 are colored, and two dots top and bottom "
       "on the right. Arrows go from 1 and 3 to top and from 2 and 4 to bottom.")


@figure("f10-etop-classifier", size=(FULL * 0.9, 1.9), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def classifier(a, b):
    a.view(-0.4, 2.4, -0.4, 1.9)
    a.label((0, 1.5), "A", pos="center")
    a.label((2, 1.5), "1", pos="center")
    a.label((0, 0), "X", pos="center")
    a.label((2, 0), "\\Omega", pos="center")
    a.arrow((0.25, 1.5), (1.75, 1.5))
    a.arrow((0, 1.28), (0, 0.22), label="m", pos="left", at=0.5)
    a.arrow((2, 1.28), (2, 0.22), label="\\top", pos="right", at=0.5)
    a.arrow((0.25, 0), (1.75, 0), label="\\chi_m", pos="below", at=0.5, color="accent")
    a.segment((0.25, 1.05), (0.45, 1.05), color="ink", width=0.5)
    a.segment((0.45, 1.05), (0.45, 1.25), color="ink", width=0.5)
    a.caption = "a pullback square"
    b.view(-0.6, 2.6, -0.4, 3.4)
    ys = {x: 3.0 - (x - 1) for x in X}
    tv = {True: (2.0, 2.4), False: (2.0, 0.6)}
    for x in X:
        col = "accent" if x in A else "ink"
        b.point((0, ys[x]), label=str(x), pos="left", color=col)
        b.arrow((0.12, ys[x]), (tv[CHI[x]][0] - 0.12, tv[CHI[x]][1]), color=col if x in A else "muted",
                width=0.6)
    b.point(tv[True], label="\\top", pos="right", color="accent")
    b.point(tv[False], label="\\bot", pos="right")
    b.caption = "$\\chi_A$ for $A = \\{1, 3\\}$"
