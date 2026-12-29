"""D9, Chapter 2, fig:infl-tribes. Tribes with w = 3 and s = 5 as a formula: an OR of five ANDs of three bits. In the
profile of the figure the third tribe agrees on true, so the result is true.

The program evaluates the formula on the profile, checks that exactly one tribe is true, and finds the pivotal
coordinates: the three members of the true tribe. It checks Pr[true] = 15961/32768 and the influence 2401/16384 of
each bit by a count over the 2^15 profiles.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style

W, S = 3, 5
# -1 is true. The third tribe (bits 7, 8, 9) is all true; every other tribe has a false member.
X = (-1, 1, -1, 1, 1, -1, -1, -1, -1, -1, -1, 1, 1, -1, 1)


def tribe_true(x, k):
    return all(t == -1 for t in x[W * k:W * k + W])


def tribes(x):
    return -1 if any(tribe_true(x, k) for k in range(S)) else 1


TRUE = [k for k in range(S) if tribe_true(X, k)]
assert TRUE == [2] and tribes(X) == -1
PIV = [i for i in range(W * S) if tribes(X[:i] + (-X[i],) + X[i + 1:]) != tribes(X)]
assert PIV == [6, 7, 8]
ALL = list(product([1, -1], repeat=W * S))
assert Fraction(sum(1 for x in ALL if tribes(x) == -1), len(ALL)) == Fraction(15961, 32768)
for i in (0, 7, 14):
    c = sum(1 for x in ALL if tribes(x) != tribes(x[:i] + (-x[i],) + x[i + 1:]))
    assert Fraction(c, len(ALL)) == Fraction(2401, 16384)

DX = 0.27
LEAF = [((i - 7) * DX + (i // W - 2) * 0.12, 0.0) for i in range(W * S)]
AND = [(LEAF[W * k + 1][0], 0.9) for k in range(S)]
TOP = (0.0, 1.75)

ALT = ("A tree drawn upside down. At the top is a node OR, joined to five nodes AND in a row. Each AND node is "
       "joined to three dots below it, fifteen dots in all, numbered 1 to 15. Filled dots are true and hollow dots "
       "false. The three dots under the middle AND node are all filled and have a ring; the middle AND node and the "
       "OR node are filled, and the lines that join them are thick. Each other group of three has at least one "
       "hollow dot, and its AND node is hollow.")


@figure("d9-infl-tribes", size=(4.25, 2.1), alt=ALT)
def tribes_fig(c):
    for k in range(S):
        hot = k in TRUE
        c.segment(AND[k], TOP, color="accent" if hot else "muted", width=1.6 if hot else style.CTRL)
        for j in range(W):
            c.segment(LEAF[W * k + j], AND[k], color="accent" if hot else "muted", width=1.6 if hot else style.CTRL)
        c.point(AND[k], color="ink", hollow=not hot, r=3.0)
        c.text((AND[k][0] + 0.1, AND[k][1]), r"AND", pos="right", size="footnotesize")
    for i, p in enumerate(LEAF):
        if i in PIV:
            c.circle(p, 0.09, color="accent", width=style.VECTOR)
        c.point(p, color="ink", hollow=X[i] == 1, r=2.4)
        c.label(p, str(i + 1), pos="below", gap=7, size="footnotesize")
    c.point(TOP, color="ink", hollow=tribes(X) == 1, r=3.4)
    c.text((TOP[0] + 0.12, TOP[1]), "OR", pos="right")
