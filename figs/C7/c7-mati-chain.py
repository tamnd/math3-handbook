"""C7, Chapter 8, fig:mati-chain. Two crossing sets with their dual numbers, and the chain that replaces them.

The program computes the ranks in the graph 12, 13, 23, 24, 34, checks that both dual solutions give each element the
same sum and have the same value 10, and that the greedy forest for these sums has the weight 10."""

from mhb.figlib import FULL, figure

EDGE = dict(a=(1, 2), b=(1, 3), c=(2, 3), d=(2, 4), e=(3, 4))


def rank(s):
    at = {v: v for v in range(1, 5)}
    for e in s:
        p, q = (at[v] for v in EDGE[e])
        at = {v: q if x == p else x for v, x in at.items()}
    return 4 - len(set(at.values()))


CROSS = {"abc": 2, "cde": 3}
CHAIN = {"c": 2, "cde": 1, "abcde": 2}


def weights(y):
    return {e: sum(v for s, v in y.items() if e in s) for e in EDGE}


assert weights(CROSS) == weights(CHAIN) == dict(a=2, b=2, c=5, d=3, e=3)
assert [rank(s) for s in ("abc", "cde", "c", "abcde")] == [2, 2, 1, 3]
assert sum(v * rank(s) for s, v in CROSS.items()) == sum(v * rank(s) for s, v in CHAIN.items()) == 10
forest = ""
for e in "cdeab":
    if rank(forest + e) == len(forest) + 1:
        forest += e
assert forest == "cda" and sum(weights(CROSS)[e] for e in forest) == 10

AT = dict(a=(0.55, 1.35), b=(0.55, 0.45), c=(1.75, 0.9), d=(2.95, 1.35), e=(2.95, 0.45))

ALT = ("Two panels with the five points a, b on the left, c in the middle and d, e on the right. (a) Two boxes overlap in c. The box S with "
       "a, b, c has the number 2, and the box T with c, d, e has the number 3. (b) Three nested boxes: around c with the number 2, around c, "
       "d, e with the number 1, around all five points with the number 2.")


@figure("c7-mati-chain", size=(FULL, 1.75), panels=2, alt=ALT)
def chain(a, b):
    for c in (a, b):
        c.view(-0.35, 3.85, -0.45, 2.45)
    a.rounded_rect(0.1, 0.02, 2.2, 1.8, 0.3, color="ink", width=1.2)
    a.rounded_rect(1.3, -0.12, 3.4, 1.94, 0.3, color="accent", width=1.6)
    a.label((0.75, 1.8), "S : 2", pos="above", size="footnotesize")
    a.label((2.8, 1.94), "T : 3", pos="above", size="footnotesize", color="accent")
    b.rounded_rect(-0.1, -0.32, 3.6, 2.08, 0.3, color="ink", width=1.2)
    b.rounded_rect(1.12, -0.1, 3.38, 1.72, 0.3, color="accent", width=1.6)
    b.rounded_rect(1.34, 0.5, 2.16, 1.3, 0.25, color="ink", width=1.2)
    b.label((0.55, 2.08), "S \\cup T : 2", pos="above", size="footnotesize")
    b.label((2.25, 1.68), "T : 1", pos="below", size="footnotesize", color="accent")
    b.label((1.78, 0.5), "S \\cap T : 2", pos="below", size="footnotesize")
    for c in (a, b):
        for e, p in AT.items():
            c.point(p, e, pos="right", color="ink", size="footnotesize")
