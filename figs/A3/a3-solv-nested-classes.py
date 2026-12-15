"""A3, Chapter 10, fig:solv-nested-classes. Abelian inside nilpotent inside solvable inside all finite groups.

The program builds Z/6, Q_8 (as left multiplications on its 8 elements), S_3 and A_5 as permutation groups. For
each it decides abelian, nilpotent (the lower central series reaches 1) and solvable (the derived series reaches 1),
and checks that each group sits in the smallest class that holds it: Z/6 abelian; Q_8 nilpotent and not abelian; S_3
solvable and not nilpotent; A_5 not solvable.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


def closure(gens, n):
    e = tuple(range(n))
    s, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in s:
                s.add(y)
                todo.append(y)
    return s


def reaches_one(g, n, step):
    h = g
    while len(h) > 1:
        k = closure({comm(x, y) for x in h for y in step(h)}, n)
        if k == h:
            return False
        h = k
    return True


def classify(g, n):
    if all(mul(a, b) == mul(b, a) for a in g for b in g):
        return "abelian"
    if reaches_one(g, n, lambda h: g):
        return "nilpotent"
    if reaches_one(g, n, lambda h: h):
        return "solvable"
    return "finite"


Z6 = closure([(1, 2, 3, 4, 5, 0)], 6)
S3 = set(permutations(range(3)))
A5 = {p for p in permutations(range(5)) if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0}
# Q_8 as left multiplication: elements 0..7 are 1, i, j, k, -1, -i, -j, -k
TAB = {(0, u): u for u in range(4)}
TAB.update({(u, 0): u for u in range(4)})
TAB.update({(1, 1): 4, (2, 2): 4, (3, 3): 4, (1, 2): 3, (2, 3): 1, (3, 1): 2, (2, 1): 7, (3, 2): 5, (1, 3): 6})


def qmul(x, y):
    s = (x >= 4) ^ (y >= 4)
    v = TAB[(x % 4, y % 4)]
    return (v + 4 * s) % 8


Q8 = closure([tuple(qmul(1, y) for y in range(8)), tuple(qmul(2, y) for y in range(8))], 8)
assert [len(Z6), len(Q8), len(S3), len(A5)] == [6, 8, 6, 60]
assert classify(Z6, 6) == "abelian"
assert classify(Q8, 8) == "nilpotent"
assert classify(S3, 3) == "solvable"
assert classify(A5, 5) == "finite"

ALT = ("Four nested rounded boxes. The outer box is all finite groups and holds A_5. Inside it the solvable groups "
       "hold S_3. Inside that the nilpotent groups hold Q_8. The innermost box, the abelian groups, holds Z/6. Each "
       "group sits in the smallest box that contains it.")

BOX = [(0.0, 0.0, 6.4, 3.3), (0.35, 0.3, 5.0, 3.0), (0.7, 0.6, 3.6, 2.7), (1.05, 0.9, 2.2, 2.4)]
NAME = [r"\text{finite}", r"\text{solvable}", r"\text{nilpotent}", r"\text{abelian}"]
COL = ["series1", "series2", "series3", "series4"]
GROUP = [(5.7, 1.4, r"A_5"), (4.3, 1.4, r"S_3"), (2.9, 1.4, r"Q_8"), (1.62, 1.4, r"\mathbb{Z}/6")]


@figure("a3-solv-nested-classes", size=(FULL, 3.3), alt=ALT)
def classes(c):
    for i, (x0, y0, x1, y1) in enumerate(BOX):
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=COL[i], width=0.6, fill=tint(COL[i], 0.85))
        c.label((x0 + 0.1, y1 - 0.05), NAME[i], pos="below right", size="footnotesize", color=COL[i])
    for x, y, t in GROUP:
        c.point((x, y), color="ink", r=1.6)
        c.label((x, y), t, pos="below", size="footnotesize")
