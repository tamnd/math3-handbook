"""P4, Chapter 8, fig:brp-spine. A tree with a spine, four generations deep.

The tree is written by hand. The program checks that the spine is a path from the founder to generation 4, and that
each individual on it has a child.
"""

from _brp import layout
from mhb.figlib import FULL, figure

# children in order; the spine is 0, 2, 5, 9, 15
TREE = {0: [1, 2, 3], 1: [4], 2: [5, 6], 3: [], 4: [7, 8], 5: [9, 10, 11], 6: [12], 7: [], 8: [13], 9: [14, 15],
        10: [16], 11: [], 12: [17, 18], 13: [], 14: [], 15: [], 16: [], 17: [], 18: []}
SPINE = [0, 2, 5, 9, 15]
X, GEN = layout(TREE)
assert all(w in TREE[v] for v, w in zip(SPINE, SPINE[1:])) and GEN[SPINE[-1]] == 4 == max(GEN.values())

ALT = ("A tree that grows downward for four generations. A thick path in colour leads from the founder v_0 through "
       "v_1, v_2 and v_3 to v_4 in the last generation. The other children of the individuals on this path start "
       "subtrees that are drawn in grey.")


@figure("p4-brp-spine", size=(0.85 * FULL, 2.5), aspect="auto", alt=ALT)
def spine(c):
    on = set(SPINE)
    for v, kids in TREE.items():
        for w in kids:
            thick = v in on and w in on
            c.path([(X[v], -GEN[v]), (X[w], -GEN[w])], color="series1" if thick else "muted", width=1.6 if thick else 0.7)
    for v in TREE:
        c.point((X[v], -GEN[v]), color="series1" if v in on else "muted", r=2.4 if v in on else 1.8)
    for j, v in enumerate(SPINE):
        c.label((X[v], -GEN[v] + (0.08 if j == 0 else 0)), f"v_{j}", pos="above right" if j == 0 else "right", gap=5,
                color="series1")
    for g in range(5):
        c.label((-0.7, -g), str(g), pos="left", size="footnotesize", color="muted")
