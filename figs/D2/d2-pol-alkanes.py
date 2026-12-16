"""D2, Chapter 10, fig:pol-alkanes. The carbon trees of the alkanes with 1 to 6 carbon atoms.

The method: the program grows all trees with at most 4 neighbours at each vertex, one leaf at a time, and keeps one
tree of each isomorphism class by a canonical string from the centre (Otter's idea: a centre vertex or a centre
edge). It checks the counts 1, 1, 1, 2, 3, 5 for 1 to 6 vertices, checks that the drawn trees lie in these classes
with one tree for each class, and that the only drawn atoms with 4 carbon neighbours are in neopentane and in
2,2-dimethylbutane.
"""

from mhb.figlib import FULL, figure, style


def canon_rooted(adj, v, parent):
    return "(" + "".join(sorted(canon_rooted(adj, w, v) for w in adj[v] if w != parent)) + ")"


def centres(adj):
    left = set(adj)
    deg = {v: len(adj[v]) for v in adj}
    while len(left) > 2:
        leaves = [v for v in left if deg[v] <= 1]
        for v in leaves:
            left.discard(v)
            for w in adj[v]:
                if w in left:
                    deg[w] -= 1
    return sorted(left)


def canon(edges, n):
    adj = {v: [] for v in range(n)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    cs = centres(adj)
    if len(cs) == 1:
        return canon_rooted(adj, cs[0], -1)
    a, b = cs
    return "".join(sorted([canon_rooted(adj, a, b), canon_rooted(adj, b, a)]))


def all_trees(nmax):
    levels = {1: {canon([], 1): []}}
    for n in range(2, nmax + 1):
        out = {}
        for es in levels[n - 1].values():
            deg = [0] * (n - 1)
            for a, b in es:
                deg[a] += 1
                deg[b] += 1
            for v in range(n - 1):
                if deg[v] < 4:
                    new = es + [(v, n - 1)]
                    out.setdefault(canon(new, n), new)
        levels[n] = out
    return levels


LEVELS = all_trees(6)
assert [len(LEVELS[n]) for n in range(1, 7)] == [1, 1, 1, 2, 3, 5]


def chain(k):
    return [(i, i + 1) for i in range(k - 1)]


# each tree: (name, positions of the atoms, bonds)
def line(k):
    return [(i, 0) for i in range(k)]


ROWS = [
    [("methane", line(1), [])],
    [("ethane", line(2), chain(2))],
    [("propane", line(3), chain(3))],
    [("butane", line(4), chain(4)), ("isobutane", line(3) + [(1, 1)], chain(3) + [(1, 3)])],
    [("pentane", line(5), chain(5)), ("isopentane", line(4) + [(1, 1)], chain(4) + [(1, 4)]),
     ("neopentane", line(3) + [(1, 1), (1, -1)], chain(3) + [(1, 3), (1, 4)])],
    [("hexane", line(6), chain(6)), ("2-methylpentane", line(5) + [(1, 1)], chain(5) + [(1, 5)]),
     ("3-methylpentane", line(5) + [(2, 1)], chain(5) + [(2, 5)]),
     ("2,2-dimethylbutane", line(4) + [(1, 1), (1, -1)], chain(4) + [(1, 4), (1, 5)]),
     ("2,3-dimethylbutane", line(4) + [(1, 1), (2, 1)], chain(4) + [(1, 4), (2, 5)])],
]
for n, row in enumerate(ROWS, start=1):
    assert {canon(es, n) for _, pts, es in row} == set(LEVELS[n]) and len(row) == len(LEVELS[n])
    assert all(len(pts) == n for _, pts, _ in row)


def quaternary(pts, es):
    deg = [0] * len(pts)
    for a, b in es:
        deg[a] += 1
        deg[b] += 1
    return [v for v in range(len(pts)) if deg[v] == 4]


QUAT = [(name, quaternary(pts, es)) for row in ROWS for name, pts, es in row if quaternary(pts, es)]
assert QUAT == [("neopentane", [1]), ("2,2-dimethylbutane", [1])]

ALT = ("Six rows of carbon trees drawn as dots joined by bonds, for 1 to 6 carbon atoms, with 1, 1, 1, 2, 3 and 5 "
       "trees, each named under it. The rows hold methane, ethane, propane, then butane and isobutane, then "
       "pentane, isopentane and neopentane, then hexane, 2-methylpentane, 3-methylpentane, 2,2-dimethylbutane and "
       "2,3-dimethylbutane. The middle atoms of neopentane and of 2,2-dimethylbutane, each with four carbon "
       "neighbours, are coloured.")

S = 0.55


@figure("d2-pol-alkanes", size=(FULL, 3.6), alt=ALT)
def alkanes(c):
    for n, row in enumerate(ROWS, start=1):
        y0 = -1.9 * (n - 1)
        c.label((-0.7, y0), rf"\mathrm{{C}}_{n}", pos="center", size="footnotesize")
        x0 = 0.0
        for name, pts, es in row:
            q = quaternary(pts, es)
            P = [(x0 + S * a, y0 + S * b) for a, b in pts]
            for a, b in es:
                c.segment(P[a], P[b], color="ink", width=style.VECTOR)
            for v, p in enumerate(P):
                c.point(p, color="series1" if v in q else "ink", r=2.6 if v in q else 1.9)
            w = S * max(a for a, _ in pts)
            c.text((x0 + w / 2, y0 - 0.85), name, size="scriptsize", color="series1" if q else "ink")
            x0 += max(w, 1.6) + 0.9
