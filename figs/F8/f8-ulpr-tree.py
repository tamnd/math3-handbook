"""F8, Chapter 3, fig:ulpr-tree. The binary tree up to level 4 with two marked branches.

The program checks that level k has 2^k points, that a branch is one point in each level, and that the two marked
branches agree exactly in the levels 0 and 1. It checks for all pairs of branches that they never meet again.
"""

from itertools import product

from mhb.figlib import FULL, figure

DEPTH = 4
LEVEL = {k: ["".join(t) for t in product("01", repeat=k)] for k in range(DEPTH + 1)}
assert all(len(set(LEVEL[k])) == 2 ** k for k in LEVEL)


def branch(s):
    """The point of the branch s in each level: the first k values of s."""
    return [s[:k] for k in range(DEPTH + 1)]


def meets(s, t):
    return [k for k in range(DEPTH + 1) if branch(s)[k] == branch(t)[k]]


assert all(meets(s, t) == list(range(len(meets(s, t)))) for s in LEVEL[DEPTH] for t in LEVEL[DEPTH])
F, G = "0010", "0101"
assert meets(F, G) == [0, 1]

ALT = ("A binary tree that grows downward with levels 0 to 4, which have 1, 2, 4, 8 and 16 points. Two branches are "
       "marked, one with a thick solid line and one with a thick dashed line. They go together from level 0 to level 1 "
       "and have different points in the levels 2, 3 and 4. Dots below the last level show that the tree goes on.")


@figure("f8-ulpr-tree", size=(FULL * 0.9, 2.5), alt=ALT)
def tree(c):
    W, h = 10.4, 1.0

    def at(s, off=0.0):
        k = len(s)
        n = int(s, 2) if s else 0
        return ((n + 0.5) * W / 2 ** k + off, -h * k)

    for k in range(DEPTH):
        for s in LEVEL[k]:
            for d in "01":
                if s + d in branch(F) or s + d in branch(G):
                    continue
                c.segment(at(s), at(s + d), color="muted", width=0.6)
    for k in range(DEPTH + 1):
        for s in LEVEL[k]:
            marked = s in branch(F) or s in branch(G)
            c.point(at(s), r=2.4 if marked else 1.5, color="accent" if marked else "ink")
        c.text((-0.25, -h * k), f"level {k}", pos="left", size="footnotesize", gap=2)
    for s, dash, off in ((F, "solid", -0.07), (G, "dashed", 0.07)):
        pts = [at(v, off if len(v) <= 1 else 0) for v in branch(s)]
        c.polyline(pts, color="accent", width=1.5, dash=dash)
        c.label(at(s), "f" if s == F else "g", pos="below", size="small", color="accent", gap=5)
    for x in (1 / 32, 0.5, 31 / 32):
        c.label((x * W, -h * DEPTH - 0.38), r"\vdots", pos="center", size="footnotesize", color="muted")
