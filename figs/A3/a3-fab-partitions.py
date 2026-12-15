"""A3, Chapter 8, fig:fab-partitions. The seven abelian groups of order p^5 as the seven partitions of 5.

The partition 5 = a_1 + ... + a_k with a_1 >= ... >= a_k is drawn as rows of a_1, ..., a_k boxes, and it stands for the
group Z/p^(a_1) x ... x Z/p^(a_k). The program lists the partitions of 5 and checks that there are seven.
"""

from mhb.figlib import FULL, figure


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [[]]
    return [[k] + rest for k in range(min(n, m), 0, -1) for rest in partitions(n - k, k)]


PARTS = partitions(5)
assert len(PARTS) == 7 and all(sum(p) == 5 for p in PARTS)


def name(p):
    return ", ".join("p" if a == 1 else f"p^{a}" for a in p)


ALT = ("Seven diagrams of boxes in a row, for the partitions 5, 4+1, 3+2, 3+1+1, 2+2+1, 2+1+1+1 and 1+1+1+1+1. Each "
       "diagram has rows of boxes of these lengths, and under it the orders of the cyclic factors, from p^5 alone to "
       "p, p, p, p, p.")


@figure("a3-fab-partitions", size=(FULL, 1.5), alt=ALT)
def parts(c):
    x0 = 0.0
    for p in PARTS:
        for i, a in enumerate(p):
            for j in range(a):
                x, y = x0 + 0.5 * j, -0.5 * i
                c.region([(x, y), (x + 0.5, y), (x + 0.5, y + 0.5), (x, y + 0.5)], color="series1", k=0.8,
                         edge="ink", width=0.5)
        c.label((x0 + 0.25 * max(p[0], 2), -2.65), name(p), pos="center", size="tiny")
        x0 += 0.5 * p[0] + 0.75
