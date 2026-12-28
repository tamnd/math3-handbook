"""A15, Chapter 7, fig:gfit-subnormal. The twelve subgroups of D_8 that are not normal, and their chains up to D_8.

The program finds all 19 subgroups of the dihedral group of order 16 and the shortest subnormal chains."""

from itertools import combinations

from mhb.figlib import FULL, figure


def elem(e, k):
    """r^k s^e as a map of Z/8."""
    return tuple(((-t if e else t) + k) % 8 for t in range(8))


GROUP = {elem(e, k) for e in (0, 1) for k in range(8)}


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(8))


def close(gens):
    out, todo = {elem(0, 0)}, [elem(0, 0)]
    while todo:
        g = todo.pop()
        for h in gens:
            x = mul(g, h)
            if x not in out:
                out.add(x)
                todo.append(x)
    return frozenset(out)


def normal(h, k):
    return h <= k and all(mul(mul(g, x), inv(g)) in h for g in k for x in h)


D8 = frozenset(GROUP)
SUBS = {close(c) for r in (1, 2) for c in combinations(sorted(GROUP), r)}
STEPS = {D8: 0}
while len(STEPS) < len(SUBS):
    n = max(STEPS.values())
    STEPS |= {h: n + 1 for h in SUBS if h not in STEPS and any(normal(h, k) for k, m in STEPS.items() if m == n)}
assert len(SUBS) == 19 and sorted(STEPS.values()) == [0] + [1] * 6 + [2] * 4 + [3] * 8

HALF = {i: close([elem(0, 2), elem(1, i)]) for i in (0, 1)}
FOUR = {i: close([elem(0, 4), elem(1, i)]) for i in range(4)}
TWO = {i: close([elem(1, i)]) for i in range(8)}
assert {h for h, n in STEPS.items() if n == 2} == set(FOUR.values())
assert {h for h, n in STEPS.items() if n == 3} == set(TWO.values())
assert {k for k in SUBS if normal(FOUR[0], k)} == {FOUR[0], HALF[0]}
LINES = ([("t", i, "f", j) for i in TWO for j in FOUR if normal(TWO[i], FOUR[j])]
         + [("f", i, "h", j) for i in FOUR for j in HALF if normal(FOUR[i], HALF[j])] + [("h", j, "g", 0) for j in HALF])
assert len(LINES) == 8 + 4 + 2 and all(normal(h, D8) for h in HALF.values())

ORDER = [0, 4, 2, 6, 1, 5, 3, 7]
X = {("t", i): 1.25 * k for k, i in enumerate(ORDER)}
X |= {("f", i): (X["t", i] + X["t", i + 4]) / 2 for i in FOUR}
X |= {("h", j): (X["f", j] + X["f", j + 2]) / 2 for j in HALF} | {("g", 0): 1.25 * 3.5}
Y = {"t": 0, "f": 1.45, "h": 2.9, "g": 4.1}


def rs(i):
    return "s" if i == 0 else "rs" if i == 1 else f"r^{i}s"


ALT = ("A tree with four rows. At the top is D8 of order 16. Below it are two groups of order 8, the one of r squared and s and "
       "the one of r squared and rs. Below each of these are two groups of order 4, the ones of r to the fourth and s, r squared "
       "s, rs and r cubed s. Below each of these are two groups of order 2. Their generators are, from left to right, s, r^4 s, "
       "r^2 s, r^6 s, rs, r^5 s, r^3 s and r^7 s. The orders 16, 8, 4 and 2 stand at the right of the rows.")


@figure("a15-gfit-subnormal", size=(FULL, 2.9), alt=ALT)
def subnormal(c):
    for a, i, b, j in LINES:
        c.segment((X[a, i], Y[a]), (X[b, j], Y[b]), width=0.9)
    for i in TWO:
        c.point((X["t", i], Y["t"]), rf"\langle {rs(i)} \rangle", pos="below", r=2.2, size="footnotesize")
    for i in FOUR:
        c.point((X["f", i], Y["f"]), rf"\langle r^4, {rs(i)} \rangle", pos="left" if i in (0, 1) else "right", r=2.2,
                size="footnotesize")
    for j in HALF:
        c.point((X["h", j], Y["h"]), rf"\langle r^2, {rs(j)} \rangle", pos="left" if j == 0 else "right", r=2.2,
                size="footnotesize")
    c.point((X["g", 0], Y["g"]), "D_8", pos="above", r=2.2)
    for k, n in (("t", 2), ("f", 4), ("h", 8), ("g", 16)):
        c.label((10.1, Y[k]), str(n), pos="center", color="muted", size="footnotesize")
