"""A15, Chapter 7, fig:gfit-series. The Fitting series of S_4 as the bottom parts of three quotients.

The program finds the normal subgroups of S_4, and in each quotient the largest nilpotent normal subgroup."""

from itertools import combinations, permutations

from mhb.figlib import WIDE, figure, tint

ID = (0, 1, 2, 3)
S4 = list(permutations(range(4)))


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(4))


def close(gens):
    out, todo = {ID}, [ID]
    while todo:
        g = todo.pop()
        for h in gens:
            x = mul(g, h)
            if x not in out:
                out.add(x)
                todo.append(x)
    return frozenset(out)


def commutators(m, n):
    return close({mul(mul(g, h), mul(inv(g), inv(h))) for g in m for h in n})


def nilpotent_above(m, n):
    """Is M/N nilpotent?"""
    low = m
    while not low <= n:
        new = close(commutators(m, low) | n)
        if new == low:
            return False
        low = new
    return True


CLASSES = {frozenset(mul(mul(g, x), inv(g)) for g in S4) for x in S4}
NORMAL = {close(set().union(*c)) for r in range(1, 3) for c in combinations(sorted(CLASSES, key=sorted), r)}
assert sorted(len(n) for n in NORMAL) == [1, 4, 12, 24]
SERIES = [frozenset({ID})]
while len(SERIES[-1]) < 24:
    low = SERIES[-1]
    SERIES.append(max((m for m in NORMAL if low <= m and nilpotent_above(m, low)), key=len))
assert [len(s) for s in SERIES] == [1, 4, 12, 24]
STEP = [len(t) // len(s) for s, t in zip(SERIES, SERIES[1:])]
assert STEP == [4, 3, 2]

NAMES = ["1", "V_4", "A_4", "S_4"]
QUOT = ["S_4", "S_4/V_4", "S_4/A_4"]
Y = [0, 1, 2, 3]
ALT = ("Four dashed horizontal lines with the labels 1, V4, A4 and S4 from bottom to top. Between them stand three bars. The bar S4 "
       "goes from 1 to the top, and its part up to V4 is shaded with the number 4. The bar S4/V4 starts at V4, and its part up "
       "to A4 is shaded with the number 3. The bar S4/A4 starts at A4 and is shaded up to the top with the number 2.")


@figure("a15-gfit-series", size=(WIDE, 2.7), alt=ALT)
def series(c):
    for y, n in zip(Y, NAMES):
        c.segment((-0.4, y), (5.3, y), color="muted", width=0.5, dash="dashed")
        c.label((-0.4, y), n, pos="left")
    for k in range(3):
        x = 0.3 + 1.7 * k
        c.path([(x, Y[k]), (x + 1, Y[k]), (x + 1, Y[k + 1]), (x, Y[k + 1])], closed=True, fill=tint("accent", 0.75), color=None,
               layer=1)
        c.path([(x, Y[k]), (x + 1, Y[k]), (x + 1, 3), (x, 3)], closed=True, width=0.9)
        if k < 2:
            c.segment((x, Y[k + 1]), (x + 1, Y[k + 1]), color="accent", width=1.4)
        c.label((x + 0.5, Y[k] + 0.5), str(STEP[k]), pos="center", color="accent")
        c.label((x + 0.5, 3), QUOT[k], pos="above")
