"""A8, Chapter 5, fig:indr-permutation. Three actions of S_4 on a tetrahedron: on the vertices, the edges and the
three pairs of opposite edges.

The program builds S_4 as permutations of {1, 2, 3, 4}, the six edges and the three pairs of opposite edges, and the
action on each set. It computes the permutation characters on the classes of 1, (1 2), (1 2)(3 4), (1 2 3) and
(1 2 3 4), checks the values 4, 2, 0, 1, 0, then 6, 2, 2, 0, 0, then 3, 1, 3, 0, 1, and checks that the number of orbits
on ordered pairs is 2, 3 and 2, the norm of each character. It also lists the objects that (1 2) fixes.
"""

import itertools

from mhb.figlib import FULL, figure

G = list(itertools.permutations((1, 2, 3, 4)))
POINTS = [frozenset([i]) for i in (1, 2, 3, 4)]
EDGES = [frozenset(e) for e in itertools.combinations((1, 2, 3, 4), 2)]
PAIRS = sorted({frozenset((e, frozenset({1, 2, 3, 4}) - e)) for e in EDGES}, key=lambda p: min(min(e) for e in p))
assert len(PAIRS) == 3


def act(g, obj):
    if isinstance(next(iter(obj)), frozenset):
        return frozenset(act(g, e) for e in obj)
    return frozenset(g[i - 1] for i in obj)


REPS = [(1, 2, 3, 4), (2, 1, 3, 4), (2, 1, 4, 3), (2, 3, 1, 4), (2, 3, 4, 1)]
SIZES = [1, 6, 3, 8, 6]
SETS = [POINTS, EDGES, PAIRS]
CHARS = [[sum(act(g, x) == x for x in X) for g in REPS] for X in SETS]
assert CHARS == [[4, 2, 0, 1, 0], [6, 2, 2, 0, 0], [3, 1, 3, 0, 1]]
RANKS = []
for X in SETS:
    orbits, seen = 0, set()
    for p in itertools.product(X, repeat=2):
        if p not in seen:
            orbits += 1
            seen |= {(act(g, p[0]), act(g, p[1])) for g in G}
    RANKS.append(orbits)
    assert orbits * 24 == sum(n * v * v for n, v in zip(SIZES, CHARS[SETS.index(X)]))
assert RANKS == [2, 3, 2]
T = (2, 1, 3, 4)
FIX_EDGES = {e for e in EDGES if act(T, e) == e}
FIX_PAIRS = [p for p in PAIRS if act(T, p) == p]
assert FIX_EDGES == {frozenset({1, 2}), frozenset({3, 4})} and len(FIX_PAIRS) == 1

ALT = ("Three drawings of a tetrahedron with vertices 1 to 4. Left: the vertices, with 3 and 4 drawn in the accent "
       "color. Middle: the edges, with the edges 12 and 34 in the accent color. Right: the edges 12 and 34 in the "
       "accent color as one pair, and the other two pairs dashed. Below: pi = 4, 2, 0, 1, 0 with rank 2; pi = 6, 2, "
       "2, 0, 0 with rank 3; pi = 3, 1, 3, 0, 1 with rank 2.")

POS = {1: (0.0, 1.15), 2: (-1.0, -0.58), 3: (1.0, -0.58), 4: (0.0, 0.05)}
LPOS = {1: "above", 2: "left", 3: "right", 4: "below"}


@figure("a8-indr-permutation", size=(FULL, 2.0), alt=ALT)
def permutation(c):
    for k in range(3):
        dx = 3.2 * k
        for e in EDGES:
            i, j = sorted(e)
            p, q = (POS[i][0] + dx, POS[i][1]), (POS[j][0] + dx, POS[j][1])
            if k == 0:
                c.segment(p, q, color="muted", width=0.5)
            elif k == 1:
                hot = e in FIX_EDGES
                c.segment(p, q, color="accent" if hot else "muted", width=1.1 if hot else 0.5)
            else:
                hot = any(e in pr for pr in FIX_PAIRS)
                c.segment(p, q, color="accent" if hot else "muted", width=1.1 if hot else 0.6,
                          dash="solid" if hot else "dashed")
        for i, (x, y) in POS.items():
            hot = k == 0 and T[i - 1] == i
            c.point((x + dx, y), label=str(i), pos=LPOS[i], r=2.2 if hot else 1.5, color="accent" if hot else "ink",
                    size="scriptsize")
        vals = ", ".join(str(v) for v in CHARS[k])
        c.label((dx, -1.2), rf"\pi = {vals}", pos="center", size="scriptsize")
        c.text((dx, -1.6), f"rank {RANKS[k]}", size="scriptsize")
