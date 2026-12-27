"""C7, Chapter 6, fig:mpol-odd-cut. A point that violates an odd cut, and a Gomory-Hu tree that shows it.

The program checks the sums at the vertices, that each tree edge shows a smallest cut between its ends, the parity of the
sides, and that 8 tenths is the smallest value of an odd cut."""

from itertools import combinations

from mhb.figlib import FULL, figure

X = {(0, 1): 8, (0, 2): 1, (1, 2): 2, (0, 3): 1, (2, 4): 7, (3, 4): 1, (3, 5): 8, (4, 5): 2}
TREE = {(0, 1): 10, (1, 2): 4, (4, 5): 4, (2, 4): 8, (3, 5): 10}
SETS = [set(s) for k in range(1, 6) for s in combinations(range(6), k)]


def value(s):
    return sum(x for (p, q), x in X.items() if (p in s) != (q in s))


def part(e):
    out = {e[0]}
    for _ in range(6):
        out |= {v for f in TREE if f != e and set(f) & out for v in f}
    return out


assert all(value({v}) == 10 for v in range(6))
for e, k in TREE.items():
    assert value(part(e)) == k == min(value(s) for s in SETS if (e[0] in s) != (e[1] in s))
ODD = [e for e in TREE if len(part(e)) % 2]
assert ODD == [(0, 1), (2, 4), (3, 5)] and part((2, 4)) == {0, 1, 2}
assert min(TREE[e] for e in ODD) == 8 == min(value(s) for s in SETS if len(s) % 2)

AT = {1: (0, 0), 0: (1.3, 1.1), 2: (1.3, -1.1), 5: (5.1, 0), 3: (3.8, 1.1), 4: (3.8, -1.1)}
POS = {1: "left", 0: "above", 2: "below", 5: "right", 3: "above", 4: "below"}
SIDE = {(0, 1): "above left", (0, 2): "right", (1, 2): "below left", (0, 3): "above right", (2, 4): "below right", (3, 4): "left",
        (3, 5): "above right", (4, 5): "below right"}
ALT = ("Two pictures with the vertices 0 to 5: a triangle 1, 0, 2 on the left and a triangle 5, 3, 4 on the right. Left picture: the edges have "
       "the labels 01: 8, 02: 1, 12: 2, 03: 1, 24: 7, 34: 1, 35: 8, 45: 2, and a vertical dashed line crosses 03 and 24. Right picture: a path "
       "0, 1, 2, 4, 5, 3 with the labels 10, 4, 8, 4, 10. The edges 01, 24 and 35 are solid, the edges 12 and 45 are dotted.")


def number(c, e, k):
    p, q = AT[e[0]], AT[e[1]]
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(k), pos=SIDE[e], size="footnotesize")


@figure("c7-mpol-odd-cut", size=(FULL, 1.75), panels=2, alt=ALT)
def odd(a, b):
    for e, x in X.items():
        a.segment(AT[e[0]], AT[e[1]], width=0.5 + 0.22 * x)
        number(a, e, x)
    a.segment((2.35, -1.6), (2.35, 1.6), color="accent", width=1.2, dash="dashed")
    for e, k in TREE.items():
        on = e in ODD
        b.segment(AT[e[0]], AT[e[1]], color="accent" if on else "muted", width=1.9, dash="solid" if on else "dotted")
        number(b, e, k)
    for c in (a, b):
        c.view(-0.6, 5.7, -1.75, 1.75)
        for v, p in AT.items():
            c.point(p, str(v), pos=POS[v], r=2.2, size="footnotesize")
