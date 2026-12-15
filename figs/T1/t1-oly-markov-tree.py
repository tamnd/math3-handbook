"""T1, Chapter 12, fig:oly-markov-tree. The Markov tree to depth 5.

The solutions of x^2 + y^2 + z^2 = 3xyz in positive integers, written with x <= y <= z, form a tree. The root is (1,
1, 1); its only new neighbour is (1, 1, 2), whose only new neighbour is (1, 2, 5). From then on each triple (x, y,
z) has two children, (x, z, 3xz - y) and (y, z, 3yz - x), found by jumping the smaller entries. The program builds
the tree to depth 5, checks every triple against the equation, and checks that a brute force search up to 1000 finds
13 triples: the 11 of the tree below 1000 and the deeper (1, 89, 233) and (1, 233, 610) on the Fibonacci branch.
"""

from mhb.figlib import FULL, figure


def children(t):
    x, y, z = t
    return [tuple(sorted((x, z, 3 * x * z - y))), tuple(sorted((y, z, 3 * y * z - x)))]


LEVELS = [[(1, 1, 1)], [(1, 1, 2)], [(1, 2, 5)]]
while len(LEVELS) < 6:
    LEVELS.append([u for t in LEVELS[-1] for u in children(t)])
TREE = [t for lev in LEVELS for t in lev]
assert all(x * x + y * y + z * z == 3 * x * y * z for x, y, z in TREE)
small = {(x, y, z) for z in range(1, 1001) for y in range(1, z + 1) for x in range(1, y + 1)
         if x * x + y * y + z * z == 3 * x * y * z}
assert len(small) == 13 and small - set(TREE) == {(1, 89, 233), (1, 233, 610)}

ALT = ("A tree drawn from left to right. The root (1, 1, 1) leads to (1, 1, 2) and then to (1, 2, 5). From there the "
       "tree branches in two at each step: (1, 5, 13) and (2, 5, 29); then (1, 13, 34), (5, 13, 194), (2, 29, 169) "
       "and (5, 29, 433); then eight triples ending with (29, 433, 37666).")


@figure("t1-oly-markov-tree", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    pos = {}
    xs = [0, 1.1, 2.2, 3.5, 5.0, 6.7]
    pos[(1, 1, 1)], pos[(1, 1, 2)], pos[(1, 2, 5)] = (xs[0], 3.5), (xs[1], 3.5), (xs[2], 3.5)
    for d in range(3, 6):
        lev = LEVELS[d]
        for i, t in enumerate(lev):
            pos[t] = (xs[d], 7 * (i + 0.5) / len(lev))
    for d in range(1, 6):
        for t in LEVELS[d - 1]:
            kids = LEVELS[d] if d < 3 else children(t)
            for u in kids:
                if u in pos:
                    c.segment(pos[t], pos[u], color="muted", width=0.5)
    for t, p in pos.items():
        c.point(p, color="series1", r=1.2)
        c.label(p, f"({t[0]}, {t[1]}, {t[2]})", pos="right" if t in LEVELS[5] else "above", size="tiny",
                math=False, halo=True)
