"""C7, Chapter 8, fig:mati-exchange. The exchange graph of I = {a, b, c, d}, one panel for each matroid.

The program computes all arcs from the two questions "no cycle?" and "different colors?", the starts and the ends, and
checks that the path g, d, f, a, e, b, h uses arcs of both kinds by turns and is a shortest one."""

from collections import deque

from mhb.figlib import FULL, figure

EDGE = dict(a=(1, 2), b=(1, 4), c=(1, 5), d=(2, 3), e=(2, 5), f=(3, 5), g=(3, 6), h=(4, 5), i=(5, 6))
COLOR = dict(zip("abcdefghi", (1, 2, 3, 4, 2, 1, 4, 5, 4)))
IN, OUT = "abcd", "efghi"


def forest(s):
    at = {v: v for v in range(1, 7)}
    for e in s:
        p, q = (at[v] for v in EDGE[e])
        if p == q:
            return False
        at = {v: q if x == p else x for v, x in at.items()}
    return True


def colors(s):
    return len({COLOR[e] for e in s}) == len(s)


def swap(y, x):
    return [e for e in IN if e != y] + [x]


FIRST = [(y, x) for y in IN for x in OUT if forest(swap(y, x))]
SECOND = [(x, y) for y in IN for x in OUT if colors(swap(y, x))]
STARTS = [x for x in OUT if forest(IN + x)]
ENDS = [x for x in OUT if colors(IN + x)]
assert STARTS == ["g", "i"] and ENDS == ["h"] and len(FIRST) == 15 and len(SECOND) == 8
PATH = "gdfaebh"
STEPS = list(zip(PATH, PATH[1:]))
assert all(s in (SECOND if k % 2 == 0 else FIRST) for k, s in enumerate(STEPS))
dist, queue = {x: 0 for x in STARTS}, deque(STARTS)
while queue:
    u = queue.popleft()
    for p, q in FIRST + SECOND:
        if p == u and q not in dist:
            dist[q] = dist[u] + 1
            queue.append(q)
assert dist["h"] == len(STEPS) == 6

AT = {y: (0.9 * k + 0.45, 1.6) for k, y in enumerate("cbad")} | {x: (0.9 * k, 0) for k, x in enumerate("hefgi")}

ALT = ("Two panels with the same vertices: c, b, a, d in the upper row and h, e, f, g, i in the lower row. Panel (a) has 15 arcs from the "
       "upper row to the lower row; the arcs d to f, a to e and b to h are thick. Panel (b) has 8 arcs from the lower row to the upper row: "
       "g to d, f to a and e to b are thick, and h to c, h to d, h to a, h to b, i to d are thin." )


def draw(c, arcs):
    c.view(-0.35, 3.95, -0.4, 2.0)
    for thick in (False, True):
        for p, q in arcs:
            if ((p, q) in STEPS) != thick:
                continue
            (x0, y0), (x1, y1) = AT[p], AT[q]
            n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            ux, uy = (x1 - x0) / n * 0.21, (y1 - y0) / n * 0.21
            c.arrow((x0 + ux, y0 + uy), (x1 - ux, y1 - uy), color="accent" if thick else "muted", width=1.8 if thick else 0.6)
    for v, p in AT.items():
        mark = v in "gh"
        c.circle(p, 0.19, color="accent" if v in PATH else "ink", fill="accent" if mark else "white", width=0.9)
        c.label(p, v, pos="center", size="footnotesize", color="white" if mark else "ink")


@figure("c7-mati-exchange", size=(FULL, 1.9), panels=2, alt=ALT)
def exchange(left, right):
    draw(left, FIRST)
    draw(right, SECOND)
