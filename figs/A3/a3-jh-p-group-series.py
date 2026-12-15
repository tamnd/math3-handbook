"""A3, Chapter 9, fig:jh-p-group-series. A series of normal subgroups of D_4 with each step of index 2.

D_4 > <r> > <r^2> > {e}, with orders 8, 4, 2, 1. Each subgroup is normal in all of D_4, and <r^2> is the center.
The program builds D_4 as permutations of the corners 0, 1, 2, 3 of a square and checks the orders, the normality
in D_4 and the center.
"""

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


E = (0, 1, 2, 3)
R = (1, 2, 3, 0)
S = (0, 3, 2, 1)
POW = [E]
for _ in range(3):
    POW.append(mul(R, POW[-1]))
D4 = POW + [mul(x, S) for x in POW]
assert len(set(D4)) == 8
CHAIN = [set(D4), set(POW), {E, POW[2]}, {E}]
assert [len(h) for h in CHAIN] == [8, 4, 2, 1]
assert all(mul(mul(g, x), inv(g)) in h for h in CHAIN for g in D4 for x in h)
CENTER = {x for x in D4 if all(mul(x, g) == mul(g, x) for g in D4)}
assert CENTER == CHAIN[2]

NAMES = ["e", "r^2", "r", "r^3", "s", "rs", "r^2 s", "r^3 s"]
BOX = [(-0.45, 0.45, 0.32), (-0.55, 1.55, 0.56), (-0.65, 3.65, 0.80), (-0.75, 7.75, 1.04)]
TITLES = [r"\{e\},\ 1", r"\langle r^2\rangle,\ 2", r"\langle r\rangle,\ 4", r"D_4,\ 8"]

ALT = ("The eight elements e, r^2, r, r^3, s, rs, r^2 s, r^3 s of D_4 in a row, inside four nested boxes. The "
       "smallest box holds e, the next holds e and r^2, the next holds the four rotations, and the largest holds all "
       "eight elements. The boxes are labelled with the subgroups and their orders 1, 2, 4 and 8.")

SX = 0.62


@figure("a3-jh-p-group-series", size=(FULL, 1.9), alt=ALT)
def pgroup(c):
    for (a, b, h), t, col, k in zip(BOX[::-1], TITLES[::-1], ["muted", "series1", "series2", "series3"],
                                    [0.9, 0.85, 0.8, 0.75]):
        c.region([(SX * a, -h), (SX * b, -h), (SX * b, h), (SX * a, h)], color=col, k=k, edge="ink", width=0.5)
    for (a, b, h), t in zip(BOX, TITLES):
        c.label((SX * b, h), t, pos="below left", size="scriptsize")
    for i, nm in enumerate(NAMES):
        c.label((SX * i, -0.05), nm, pos="center", size="footnotesize")
