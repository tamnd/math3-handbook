"""F3, Chapter 1, fig:zfc-foundation. Left: the set x = {0, {0}, {{0}}} with the membership arrows among its
elements, and the empty set as the element with no arrow into it. Right: a loop a in b in a, which foundation forbids.

The program builds the three sets as frozensets, computes the arrows u -> v for u in v among the elements of x, and
checks that the empty set is the only element of x with no arrow into it from x.
"""

from mhb.figlib import FULL, figure, tint

E = frozenset()
S1 = frozenset({E})
S2 = frozenset({S1})
X = [E, S1, S2]
ARROWS = [(i, j) for i, u in enumerate(X) for j, v in enumerate(X) if u in v]
assert ARROWS == [(0, 1), (1, 2)]
MINIMAL = [i for i, u in enumerate(X) if not any(v in u for v in X)]
assert MINIMAL == [0]

NAMES = [r"\emptyset", r"\{\emptyset\}", r"\{\{\emptyset\}\}"]
POS = [(0, 0), (1.6, 0), (3.2, 0)]
ALT = ("Two panels. Left: a rounded box labelled x with three dots, the empty set, the set of the empty set, and the "
       "set of that, in a row. Arrows go from the empty set to the second dot and from the second dot to the third, "
       "one arrow for each membership. The empty set is in the accent colour: no arrow comes into it. Right: two dots "
       "a and b with an arrow from a to b and another from b back to a, a loop that foundation forbids.")


@figure("f3-zfc-foundation", size=(FULL * 0.9, 1.6), panels=2, ratios=(1.3, 0.7), alt=ALT)
def foundation(l, r):
    l.rounded_rect(-0.6, -0.7, 3.8, 0.7, 0.3, color="ink", width=0.6)
    l.label((-0.6, 0.7), "x", pos="above left")
    for i, j in ARROWS:
        l.arrow((POS[i][0] + 0.12, 0), (POS[j][0] - 0.12, 0), width=0.6)
    for i, p in enumerate(POS):
        m = i in MINIMAL
        l.point(p, NAMES[i], pos="below", color="accent" if m else "ink")
    l.caption = r"$\emptyset$ is $\in$-minimal in $x$"
    a, b = (0, 0), (1.6, 0)
    r.rounded_rect(-0.6, -0.7, 2.2, 0.7, 0.3, color="muted", width=0.6, dash="dashed")
    r.path([(0.1, 0.08), (0.8, 0.4), (1.5, 0.08)], smooth=True, arrow="->", width=0.6)
    r.path([(1.5, -0.08), (0.8, -0.4), (0.1, -0.08)], smooth=True, arrow="->", width=0.6)
    r.point(a, "a", pos="left")
    r.point(b, "b", pos="right")
    r.caption = r"$a \in b \in a$: forbidden"
