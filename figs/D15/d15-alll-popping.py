"""D15, Chapter 8, fig:alll-popping. Cycle popping on four vertices (ex:alll-popping).

The graph has the vertices 0, 1, 2, 3, the edges 01, 03, 12, 13, 23 and the root 0. The stacks, top first, are
(2, 3, 0) at 1, (1, 1, 3) at 2 and (2, 0) at 3. The program runs partial rejection sampling on the stacks (all
visible cycles pop in each round) and Wilson's algorithm on the same stacks, from 1, 2, 3 in this order. It checks
the rounds of the example, that both give the tree 1 -> 0, 2 -> 3, 3 -> 0 and pop 2, 2 and 1 arrows at 1, 2 and 3,
and that 8 of the 18 choices of arrows are spanning trees.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style

EDGES = [(0, 1), (0, 3), (1, 2), (1, 3), (2, 3)]
ROOT = 0
NBR = {x: sorted({b for a, b in EDGES if a == x} | {a for a, b in EDGES if b == x}) for x in range(4)}
STACKS = {1: [2, 3, 0], 2: [1, 1, 3], 3: [2, 0]}
assert all(all(h in NBR[x] for h in s) for x, s in STACKS.items())


def cycles(y):
    """The vertices on the cycles of the arrows y (a map from each x != ROOT to its head)."""
    on = set()
    for s in y:
        path, u = [], s
        while u != ROOT and u not in path:
            path.append(u)
            u = y[u]
        if u != ROOT:
            on |= set(path[path.index(u):])
    return on


def prs():
    level = {x: 0 for x in STACKS}
    rounds = []
    while True:
        y = {x: STACKS[x][level[x]] for x in STACKS}
        on = cycles(y)
        rounds.append((y, on))
        if not on:
            return rounds, level
        for x in on:
            level[x] += 1


def wilson():
    read = {x: 0 for x in STACKS}
    tree, intree = {}, {ROOT}
    for start in (1, 2, 3):
        u = start
        while u not in intree:
            tree[u] = STACKS[u][read[u]]
            read[u] += 1
            u = tree[u]
        u = start
        while u not in intree:
            intree.add(u)
            u = tree[u]
    return tree, {x: read[x] - 1 for x in read}


ROUNDS, POPPED = prs()
assert [(r[0], r[1]) for r in ROUNDS] == [
    ({1: 2, 2: 1, 3: 2}, {1, 2}),
    ({1: 3, 2: 1, 3: 2}, {1, 2, 3}),
    ({1: 0, 2: 3, 3: 0}, set()),
]
assert POPPED == {1: 2, 2: 2, 3: 1}
assert wilson() == ({1: 0, 2: 3, 3: 0}, POPPED)
CHOICES = [dict(zip((1, 2, 3), c)) for c in itertools.product(NBR[1], NBR[2], NBR[3])]
assert len(CHOICES) == 18 and sum(not cycles(y) for y in CHOICES) == 8

ALT = ("Three drawings of one graph with four vertices: 0 on the left, drawn as a ring because it is the root, 1 at "
       "the top, 2 on the right and 3 at the bottom. Grey lines show the edges 01, 03, 12, 13 and 23. In round 0 "
       "the arrows are 1 to 2, 2 to 1 and 3 to 2; the two arrows between 1 and 2 form a cycle and are in colour. "
       "In round 1 the arrows are 1 to 3, 3 to 2 and 2 to 1, all in colour, a cycle through 1, 3 and 2. In round "
       "2 the arrows are 1 to 0, 2 to 3 and 3 to 0, all black, and they form a spanning tree.")

POS = {0: (0.0, 0.0), 1: (1.0, 0.75), 2: (2.0, 0.0), 3: (1.0, -0.75)}


def arrow(c, a, b, color, both):
    p, q = POS[a], POS[b]
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    n = (-u[1], u[0])
    off = 0.06 if both else 0.0
    s = 0.13
    c.arrow((p[0] + s * u[0] + off * n[0], p[1] + s * u[1] + off * n[1]),
            (q[0] - s * u[0] + off * n[0], q[1] - s * u[1] + off * n[1]), color=color, width=style.CURVE)


def panel(c, i):
    y, on = ROUNDS[i]
    for a, b in EDGES:
        c.segment(POS[a], POS[b], color="light", width=style.VECTOR)
    for x, h in y.items():
        arrow(c, x, h, "series2" if x in on else "ink", y.get(h) == x)
    for v, p in POS.items():
        if v == ROOT:
            c.point(p, r=3.2, hollow=True, color="series1")
        else:
            c.point(p, r=2.0)
        c.label(p, str(v), pos={0: 180, 1: 90, 2: 0, 3: -90}[v], size="footnotesize", gap=4.5)
    words = {0: "round 0", 1: "round 1", 2: "round 2: a tree"}[i]
    c.text((1.0, -1.42), words, size="footnotesize")


@figure("d15-alll-popping", size=(FULL, 1.6), panels=3, alt=ALT)
def draw(a, b, c):
    for i, cv in enumerate((a, b, c)):
        panel(cv, i)
