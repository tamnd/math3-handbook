"""D2, Chapter 7, fig:smb-narayana. The 14 plane trees with 4 edges, in rows by the number of leaves.

The method: the program builds the plane trees with 4 edges from the Dyck paths of semilength 4 (a step U goes down to
a new child, a step D goes back up), counts the leaves of each, and checks that the rows have 1, 6, 6, 1 trees, the
Narayana numbers N(4, k) = binom(4, k) binom(4, k - 1)/4. It draws each tree with the leaves spaced one unit apart and
each inner vertex above the middle of its children. The leaves are in series1.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, style

N = 4
DYCK = []
for w in product("UD", repeat=2 * N):
    h, good = 0, True
    for s in w:
        h += 1 if s == "U" else -1
        good = good and h >= 0
    if good and h == 0:
        DYCK.append("".join(w))
assert len(DYCK) == 14


def tree(word):
    """Children lists of the plane tree of a Dyck word; vertex 0 is the root."""
    kids, stack = {0: []}, [0]
    for s in word:
        if s == "U":
            v = len(kids)
            kids[v] = []
            kids[stack[-1]].append(v)
            stack.append(v)
        else:
            stack.pop()
    return kids


def layout(kids):
    pos, nxt = {}, [0.0]

    def place(v, d):
        if not kids[v]:
            pos[v] = (nxt[0], -d)
            nxt[0] += 1.0
        else:
            for k in kids[v]:
                place(k, d + 1)
            xs = [pos[k][0] for k in kids[v]]
            pos[v] = ((min(xs) + max(xs)) / 2, -d)

    place(0, 0)
    return pos


TREES = [tree(w) for w in DYCK]
ROWS = [[t for t in TREES if sum(1 for v in t if not t[v]) == k] for k in range(1, N + 1)]
assert [len(r) for r in ROWS] == [comb(N, k) * comb(N, k - 1) // N for k in range(1, N + 1)] == [1, 6, 6, 1]

ALT = ("Fourteen small trees in four rows, with the root at the top. The first row has the path of four edges, with "
       "one leaf. The second row has six trees with two leaves, the third six trees with three leaves, and the last "
       "row the star with four leaves. The leaves are blue and the other vertices black.")


@figure("d2-smb-narayana", size=(FULL, 3.0), alt=ALT)
def narayana(c):
    s = 0.42
    for k, row in enumerate(ROWS, start=1):
        y0 = -(k - 1) * 2.35
        c.label((-1.0, y0 - 0.6), rf"k = {k}", pos="center", size="footnotesize", color="muted")
        x0 = 0.0
        for t in row:
            pos = layout(t)
            xmin = min(p[0] for p in pos.values())
            xmax = max(p[0] for p in pos.values())
            P = {v: (x0 + (p[0] - xmin) * s * 1.6, y0 + p[1] * s) for v, p in pos.items()}
            for v, ks in t.items():
                for u in ks:
                    c.segment(P[v], P[u], color="ink", width=style.VECTOR)
            for v, p in P.items():
                c.point(p, color="series1" if not t[v] else "ink", r=2.0 if not t[v] else 1.5)
            x0 += (xmax - xmin) * s * 1.6 + 1.1
