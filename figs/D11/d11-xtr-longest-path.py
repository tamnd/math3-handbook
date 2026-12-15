"""D11, Chapter 4, fig:xtr-longest-path. A longest path, the neighbours of its first vertex, and the long cycle.

The graph has 7 vertices and 14 edges, and every vertex has degree at least 3. The method: the program lists all
paths by search and checks that v0, v1, ..., v6 is a longest path, with 6 edges. The neighbours of v0 are v1, v2
and v4, all on the path, as they must be. The farthest of them is v4, and the cycle v0 v1 v2 v3 v4 v0 has length 5,
at least 3 + 1.
"""

from mhb.figlib import FULL, figure, tint

N = 7
E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (0, 2), (0, 4), (1, 3), (1, 5), (2, 6), (3, 5), (4, 6), (3, 6)]
ADJ = {v: {w for e in E for w in e if v in e and w != v} for v in range(N)}
assert min(len(ADJ[v]) for v in range(N)) == 3 and len(ADJ[0]) == 3

LONGEST = 0


def dfs(p):
    global LONGEST
    LONGEST = max(LONGEST, len(p) - 1)
    for w in ADJ[p[-1]]:
        if w not in p:
            dfs(p + [w])


for v in range(N):
    dfs([v])
PATH = list(range(N))
assert LONGEST == 6 and all((a, a + 1) in E for a in range(N - 1))
NB = sorted(ADJ[0])
assert NB == [1, 2, 4] and max(NB) + 1 == 5 >= len(ADJ[0]) + 1

ALT = ("Seven vertices v0 to v6 in a row, joined by a thick path from left to right. Above the row, two arcs join v0 "
       "to v2 and to v4, and the region under the arc from v0 to v4 is shaded: the cycle v0, v1, v2, v3, v4. Below "
       "the row, thin arcs show the other six edges of the graph.")

S = 0.75


def arc_edge(c, a, b, up, **kw):
    x0, x1 = a * S, b * S
    c.arc(((x0 + x1) / 2, 0.0), (x1 - x0) / 2, 0 if up else 180, 180 if up else 360, **kw)


@figure("d11-xtr-longest-path", size=(FULL, 2.2), alt=ALT)
def longest(c):
    import math
    r = 2 * S
    pts = [(2 * S + r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in range(0, 181, 5)]
    c.polygon(pts, fill=tint("accent", 0.85), color=None)
    for a, b in E:
        if b == a + 1:
            continue
        if a == 0:
            arc_edge(c, a, b, True, color="accent", width=1.1)
        else:
            arc_edge(c, a, b, False, color="muted", width=0.6)
    for a in range(N - 1):
        c.segment((a * S, 0), ((a + 1) * S, 0), color="ink", width=1.6)
    for v in range(N):
        c.point((v * S, 0), r=2.2)
        c.label((v * S, 0), f"v_{v}", pos="below left" if v else "left", size="footnotesize")
