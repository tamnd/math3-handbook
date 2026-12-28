"""A15, Chapter 7, fig:gfit-p-solvable. The p', p series of A_4 x S_3 for p = 2 and p = 3.

The program finds the largest normal p'-subgroup and the largest normal p-subgroup of each quotient."""

from itertools import combinations, permutations

from mhb.figlib import WIDE, figure

ID = tuple(range(7))


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(7))


def even(g):
    return sum(g[i] > g[j] for i in range(len(g)) for j in range(i + 1, len(g))) % 2 == 0


GROUP = [a + tuple(4 + i for i in b) for a in permutations(range(4)) if even(a) for b in permutations(range(3))]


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


CLASSES = {frozenset(mul(mul(g, x), inv(g)) for g in GROUP) for x in GROUP}
NORMAL = {close(c) for c in CLASSES}
while True:
    new = {close(m | n) for m, n in combinations(NORMAL, 2)} - NORMAL
    if not new:
        break
    NORMAL |= new
assert len(GROUP) == 72


def is_p(n, p):
    while n % p == 0:
        n //= p
    return n == 1


def series(p):
    out, prime = [frozenset({ID})], False
    while len(out[-1]) < 72:
        low = out[-1]
        good = [m for m in NORMAL if low <= m and
                (is_p(len(m) // len(low), p) if prime else len(m) // len(low) % p)]
        out.append(max(good, key=len))
        prime = not prime
    return [len(s) for s in out]


ORDERS = {p: series(p) for p in (2, 3)}
assert ORDERS == {2: [1, 3, 24, 72], 3: [1, 4, 36, 72]}
NAMES = {2: ["1", r"O_{2'}(G)", r"O_{2',2}(G)", "G"], 3: ["1", r"O_{3'}(G)", r"O_{3',3}(G)", "G"]}
ALT = ("Two chains of four points, each from 1 at the bottom to G at the top. Left, for p = 2: the points between are the largest "
       "normal 2'-subgroup and the group O_{2',2}(G), and the steps have the numbers 3, 8 and 3 from below. Right, for p = 3: "
       "the points between are O_{3'}(G) and O_{3',3}(G), and the steps have the numbers 4, 9 and 2. The middle step of each "
       "chain is a thick line.")


@figure("a15-gfit-p-solvable", size=(WIDE, 2.7), panels=2, alt=ALT)
def p_solvable(*cs):
    for c, p in zip(cs, (2, 3)):
        for k in range(3):
            step = ORDERS[p][k + 1] // ORDERS[p][k]
            thick = k == 1
            assert thick == is_p(step, p)
            col = "accent" if thick else "ink"
            c.segment((0, k), (0, k + 1), width=3.0 if thick else 0.9, color=col)
            c.label((0, k + 0.5), str(step), pos="right", color=col, gap=5)
        for k, n in enumerate(NAMES[p]):
            c.point((0, k), n, pos="left", r=2.4, gap=5)
        c.view(-1.5, 1.0, -0.2, 3.2)
        c.caption = f"$p = {p}$"
