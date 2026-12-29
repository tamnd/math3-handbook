"""D13, Chapter 9, fig:glt-bond. The 4-cycle with the edges 12, 23, 34, 14 and its bond lattice, with the Möbius
values mu(0, sigma). Checked: the bond lattice is computed as the set of partitions whose blocks induce connected
subgraphs; it has 1, 4, 6, 1 elements by rank; the Möbius function is computed by the recursion, and the sum of
mu(0, sigma) t^(3 - rank) is t^3 - 4t^2 + 6t - 3."""

from mhb.figlib import figure

V = [1, 2, 3, 4]
EDGES = [(1, 2), (2, 3), (3, 4), (1, 4)]


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def connected(block):
    seen, todo = {block[0]}, [block[0]]
    while todo:
        u = todo.pop()
        for a, b in EDGES:
            for x, y in ((a, b), (b, a)):
                if x == u and y in block and y not in seen:
                    seen.add(y)
                    todo.append(y)
    return len(seen) == len(block)


BOND = [frozenset(frozenset(b) for b in p) for p in partitions(V) if all(connected(b) for b in p)]


def leq(s, t):
    return all(any(b <= c for c in t) for b in s)


def rank(s):
    return 4 - len(s)


BY = {k: [s for s in BOND if rank(s) == k] for k in range(4)}
assert [len(BY[k]) for k in range(4)] == [1, 4, 6, 1]
ORDER = sorted(BOND, key=rank)
MU = {}
for s in ORDER:
    MU[s] = 1 if rank(s) == 0 else -sum(MU[u] for u in ORDER if leq(u, s) and u != s)
coef = [sum(MU[s] for s in BY[k]) for k in range(4)]
assert coef == [1, -4, 6, -3]


def name(s):
    return "|".join("".join(map(str, sorted(b))) for b in sorted(s, key=lambda b: (-len(b), min(b))))


ROW1 = ["12|3|4", "23|1|4", "34|1|2", "14|2|3"]
ROW2 = ["123|4", "124|3", "12|34", "14|23", "134|2", "234|1"]
assert sorted(ROW1) == sorted(name(s) for s in BY[1]) and sorted(ROW2) == sorted(name(s) for s in BY[2])
BYNAME = {name(s): s for s in BOND}
DX, DY, D = 0.72, 0.62, 0.11
SQ = {1: (0, 0), 2: (0.55, 0), 3: (0.55, 0.55), 4: (0, 0.55)}
OX = -3.05

ALT = ("Left: the 4-cycle, a square with the vertices 1 at the lower left, 2 at the lower right, 3 at the upper right "
       "and 4 at the upper left. Right: its bond lattice in four rows, each partition with its Möbius value. Bottom: "
       "1|2|3|4 with value 1. Second row: 12|3|4, 23|1|4, 34|1|2 and 14|2|3, each with value -1. Third row: 123|4, "
       "124|3, 12|34, 14|23, 134|2 and 234|1, each with value 1. Top: 1234 with value -3. Lines join each partition "
       "to the partitions of the next row that it refines.")


@figure("d13-glt-bond", size=(5.3, 2.2), aspect="equal", alt=ALT)
def bond(c):
    for a, b in EDGES:
        c.segment((OX + SQ[a][0], 0.62 + SQ[a][1]), (OX + SQ[b][0], 0.62 + SQ[b][1]), color="ink", width=0.9)
    for v, pos in [(1, "below left"), (2, "below right"), (3, "above right"), (4, "above left")]:
        c.point((OX + SQ[v][0], 0.62 + SQ[v][1]), label=str(v), pos=pos, r=1.3)
    at = {}
    for k, row in enumerate([["1|2|3|4"], ROW1, ROW2, ["1234"]]):
        for i, nm in enumerate(row):
            at[nm] = ((i - (len(row) - 1) / 2) * DX, k * DY)
    for s in BOND:
        for t in BOND:
            if leq(s, t) and rank(t) == rank(s) + 1:
                (x0, y0), (x1, y1) = at[name(s)], at[name(t)]
                c.segment((x0, y0 + D), (x1, y1 - D), color="muted", width=0.5)
    for nm, (x, y) in at.items():
        c.label((x, y), nm, pos="center", size="footnotesize")
        m = MU[BYNAME[nm]]
        c.label((x + 0.25, y), str(m) if m > 0 else "-" + str(-m), pos="right", size="scriptsize", color="accent")
