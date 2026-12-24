"""P8, Chapter 12, fig:gnc-tree. The first levels of a tree of partitions and the branch of one point.

A node is (place, index, children), and the last child is the rest. The program checks that the rest keeps the index,
that each piece has the index of the node plus 1, and that the branch has the indices 0, 0, 0, 1, 2.
"""

from mhb.figlib import FULL, figure

LEVEL_4 = [(1.35, 2, []), (2.05, 2, []), (2.75, 1, [])]
T_NODE = (2.05, 1, LEVEL_4)
RIGHT = (3.6, 0, [T_NODE, (3.35, 1, [(3.35, 2, []), (3.95, 1, [])]), (4.9, 0, [(4.6, 1, []), (5.4, 0, [])])])
TREE = (0.6, 0, [
    (-3.1, 1, [
        (-4.9, 2, [(-5.4, 3, []), (-4.7, 2, [(-5.1, 3, []), (-4.4, 2, [])])]),
        (-3.9, 2, [(-3.9, 3, []), (-3.3, 2, [])]),
        (-2.4, 1, [(-2.7, 2, []), (-2.0, 1, [(-2.4, 2, []), (-1.7, 1, [])])])]),
    (2.2, 0, [
        (-0.6, 1, [(-1.1, 2, []), (-0.4, 1, [(-0.8, 2, []), (-0.1, 1, [])])]),
        (0.9, 1, [(0.5, 2, []), (1.2, 1, [(0.4, 2, [])])]),
        RIGHT])])
TREE[2][1][2][1][2][1][2].append((0.85, 1, []))
BRANCH = [TREE, TREE[2][1], RIGHT, T_NODE, LEVEL_4[0]]


def check(node):
    x, k, children = node
    for i, child in enumerate(children):
        assert child[1] == (k if i == len(children) - 1 and len(children) > 1 else k + 1)
        check(child)
    assert [c[0] for c in children] == sorted(c[0] for c in children)


check(TREE)
assert [node[1] for node in BRANCH] == [0, 0, 0, 1, 2]
assert all(any(b is c for c in a[2]) for a, b in zip(BRANCH, BRANCH[1:]))
assert BRANCH[1] is TREE[2][-1] and BRANCH[2] is BRANCH[1][2][-1] and BRANCH[3] is not RIGHT[2][-1]

ALT = ("A tree with its root at the top and five levels. Each node has a number, 0 at the root. Along the last "
       "line of each node the number stays the same, along the other lines it grows by 1. A coloured path goes from the root twice "
       "to the right and then twice to the left, and ends at the point t with the number 2.")


@figure("p8-gnc-tree", size=(0.95 * FULL, 2.3), aspect="auto", alt=ALT)
def tree(c):
    c.view(-7.2, 5.9, -4.55, 0.35)
    marked = {id(n) for n in BRANCH}

    def draw(node, level):
        x, k, children = node
        for child in children:
            on = id(node) in marked and id(child) in marked
            c.segment((x, -level), (child[0], -level - 1), color="accent" if on else "muted", width=1.6 if on else 0.6)
            draw(child, level + 1)
        on = id(node) in marked
        c.point((x, -level), color="accent" if on else "ink", r=1.9 if on else 1.2)
        left = x in (-3.1, -0.6)   # there the line from the node above comes from the right
        c.label((x - 0.06 if left else x + 0.06, -level), str(k), pos="left" if left else "right", size="footnotesize", color="accent" if on else "ink", gap=1.6)

    draw(TREE, 0)
    c.label((LEVEL_4[0][0], -4), "t", pos="below", color="accent", size="footnotesize")
    for level in range(5):
        c.label((-7.1, -level), f"level ${level}$", pos="right", math=False, size="footnotesize", gap=0)
