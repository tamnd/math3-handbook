"""F10, Chapter 6, fig:intl-diaconescu. The two subsets of 2 = {0, 1} in the proof of Diaconescu's theorem.

U_i = {x in 2 : x = i or p}. If p holds, U_0 = U_1 = {0, 1}; if p fails, U_0 = {0} and U_1 = {1}. The program builds
both cases, checks these sets, and checks over all choice functions (one point of each U_i, and one value when
U_0 = U_1) that a choice function that picks two different points occurs only in the case where p fails. The pictures show one choice function in each
case.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint


def sets(p):
    return [frozenset(x for x in (0, 1) if x == i or p) for i in (0, 1)]


assert sets(True) == [frozenset({0, 1})] * 2
assert sets(False) == [frozenset({0}), frozenset({1})]
for p in (True, False):
    U0, U1 = sets(p)
    for c0, c1 in product(U0, U1):
        if U0 == U1 and c0 != c1:
            continue                        # a function on the set {U_0, U_1} gives one value to one element
        if c0 != c1:
            assert not p
PICK = {True: (0, 0), False: (0, 1)}
for p, (c0, c1) in PICK.items():
    assert c0 in sets(p)[0] and c1 in sets(p)[1]

ALT = ("Two panels. In each, two rounded boxes U0 and U1 side by side, each with the points 0 and 1. In the first "
       "panel, p holds, and both points are in both boxes; the chosen point 0 is ringed in each box. In the second "
       "panel, p fails, U0 holds only 0 and U1 holds only 1, and the chosen points 0 and 1 are ringed.")


def case(c, p):
    c.view(-0.3, 3.3, -0.6, 1.6)
    for i, x0 in enumerate((0.0, 1.8)):
        c.rounded_rect(x0, 0.0, x0 + 1.2, 1.0, 0.15, color="ink", width=0.6, fill=tint("accent", 0.9))
        c.label((x0 + 0.6, 1.0), f"U_{i}", pos="above")
        for x, px in ((0, x0 + 0.35), (1, x0 + 0.85)):
            if x not in sets(p)[i]:
                continue
            c.point((px, 0.5), label=str(x), pos="below", gap=7.0)
            if PICK[p][i] == x:
                c.circle((px, 0.5), 0.13, color="accent", width=0.8)


@figure("f10-intl-diaconescu", size=(FULL * 0.9, 1.6), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def diaconescu(a, b):
    case(a, True)
    a.caption = "$p$ holds: $U_0 = U_1 = \\{ 0, 1 \\}$"
    case(b, False)
    b.caption = "$p$ fails: $U_0 = \\{ 0 \\}$, $U_1 = \\{ 1 \\}$"
