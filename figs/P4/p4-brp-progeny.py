"""P4, Chapter 8, fig:brp-progeny. A tree with 9 members, and the walk S_j - j that counts its open members.

The list is a queue: the first individual on it is taken. The program builds the tree from the numbers of children in
this order, and checks that the walk is at -1 for the first time at 9.
"""

from _brp import layout
from mhb.figlib import FULL, figure

XI = [3, 0, 2, 2, 0, 0, 1, 0, 0]
TREE, born = {0: []}, 1
for v, k in enumerate(XI):
    TREE[v] = list(range(born, born + k))
    born += k
assert born == len(XI) == 9
WALK = [0]
for k in XI:
    WALK.append(WALK[-1] + k - 1)
assert WALK[-1] == -1 and min(WALK[:-1]) >= 0 and max(WALK) == 3
X, GEN = layout(TREE)

ALT = ("Two panels. (a) A tree with the members 1 to 9 on four levels. 1 has the children 2, 3 and 4. 3 has 5 and 6, "
       "4 has 7 and 8, and 7 has 9. (b) A path with 9 steps that starts at 0, goes up to 3 at step 4 and ends at "
       "-1 at step 9. Before the last step it is never below 0.")


@figure("p4-brp-progeny", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def progeny(a, b):
    for v, kids in TREE.items():
        for w in kids:
            a.path([(X[v], -GEN[v]), (X[w], -GEN[w])], color="muted", width=0.7)
    for v in TREE:
        a.point((X[v], -GEN[v]), str(v + 1), pos="right", color="series1", lcolor="ink", r=2.4, size="footnotesize")
    a.caption = "the members in the order of the list"
    b.axes(0, 10.5, -1, 3, xlabel="j", ylabel="S_j - j", xticks=[3, 6, 9], yticks=[-1, 1, 2, 3], over=0.3)
    b.path([(0, -1), (9, -1)], color="muted", width=0.5, dash="dashed")
    b.path(list(enumerate(WALK)), color="series1", width=1.0)
    b.points(list(enumerate(WALK))[:-1], color="series1", r=1.7)
    b.point((9, -1), "N = 9", pos="right", color="series2", r=2.2, size="footnotesize")
    b.caption = "the walk"
