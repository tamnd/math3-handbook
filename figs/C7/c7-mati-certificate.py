"""C7, Chapter 8, fig:mati-certificate. The graph with f in the color 4 and the set S that proves the maximum 4.

The program finds the largest common independent sets by trying all sets, and the smallest value of r1(S) + r2(rest)."""

from itertools import combinations

from mhb.figlib import FULL, figure

AT = {1: (0, 1.6), 2: (2, 1.6), 3: (4.2, 1.6), 4: (0, 0), 5: (2, 0), 6: (4.2, 0)}
EDGE = dict(a=(1, 2), b=(1, 4), c=(1, 5), d=(2, 3), e=(2, 5), f=(3, 5), g=(3, 6), h=(4, 5), i=(5, 6))
COLOR = dict(zip("abcdefghi", (1, 2, 3, 4, 2, 4, 4, 5, 4)))


def classes(edges):
    at = {v: v for v in AT}
    for e in edges:
        p, q = (at[v] for v in EDGE[e])
        at = {v: q if x == p else x for v, x in at.items()}
    return {frozenset(v for v in AT if at[v] == k) for k in at.values()}


def r1(s):
    return 6 - len(classes(s))


def r2(s):
    return len({COLOR[e] for e in s})


ALL = [set(s) for k in range(10) for s in combinations(EDGE, k)]
assert max(len(s) for s in ALL if r1(s) == len(s) == r2(s)) == 4
assert min(r1(s) + r2(set(EDGE) - s) for s in ALL) == 4
S = set("abceh")
assert (r1(S), r2(set(EDGE) - S)) == (3, 1) and {COLOR[e] for e in EDGE if e not in S} == {4}
assert classes(S) == {frozenset({1, 2, 4, 5}), frozenset({3}), frozenset({6})}

ALT = ("The six villages again. The solid edges a, b, c, e, h join the vertices 1, 2, 4, 5, which lie in one rounded box. The vertices 3 "
       "and 6 lie in boxes of their own. The dashed edges d, f, g, i, all of the color 4, run between the boxes.")


@figure("c7-mati-certificate", size=(FULL * 0.74, 2.1), alt=ALT)
def certificate(c):
    c.view(-0.8, 5.0, -0.65, 2.25)
    for x0, y0, x1, y1 in ((-0.6, -0.5, 2.5, 2.1), (3.75, 1.15, 4.65, 2.05), (3.75, -0.45, 4.65, 0.45)):
        c.rounded_rect(x0, y0, x1, y1, 0.35, color="muted", fill="light", width=0.8)
    for e, (p, q) in EDGE.items():
        a, b = AT[p], AT[q]
        c.segment(a, b, color="ink" if e in S else "accent", width=2.0 if e in S else 1.2, dash=None if e in S else "dashed")
        t = 0.3 if e == "c" else 0.5
        m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        c.circle(m, 0.21, color="white", fill="white", width=0.4)
        c.label(m, f"{e} : {COLOR[e]}", pos="center", size="scriptsize", color="ink" if e in S else "accent")
    for v, p in AT.items():
        c.circle(p, 0.19, color="ink", fill="white", width=0.8)
        c.label(p, str(v), pos="center", size="footnotesize")
