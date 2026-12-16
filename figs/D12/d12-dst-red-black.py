"""D12, Chapter 4, fig:dst-red-black. A red-black tree and the 2-3-4 tree that it codes.

The red-black tree has the black root 20 with the red left child 10 and the black right child 27; 10 has the black
children 6 and 13; 6 has the red left child 3, 13 the red right child 16, and 27 the red children 24 and 30. Merging
each black node with its red children gives the 2-3-4 tree on the right: the root (10, 20) and the leaves (3, 6),
(13, 16) and (24, 27, 30). The method: the program checks the search-tree order, that the root is black, that no red
node has a red child, that all paths from the root to an empty subtree meet 3 black nodes, counting the root and the
empty subtree, and that merging gives the 2-3-4 tree drawn, with all leaves at the same depth.
"""

from mhb.figlib import FULL, figure, style, tint

# (key, colour, left, right)
TREE = (20, "B",
        (10, "R", (6, "B", (3, "R", None, None), None), (13, "B", None, (16, "R", None, None))),
        (27, "B", (24, "R", None, None), (30, "R", None, None)))


def inorder(t):
    return [] if t is None else inorder(t[2]) + [t[0]] + inorder(t[3])


def black_heights(t):
    if t is None:
        return {1}
    own = 1 if t[1] == "B" else 0
    return {own + b for b in black_heights(t[2]) | black_heights(t[3])}


def no_red_red(t):
    if t is None:
        return True
    kids = [u for u in (t[2], t[3]) if u is not None]
    return all(not (t[1] == "R" and u[1] == "R") for u in kids) and all(no_red_red(u) for u in kids)


def merge(t):
    """The 2-3-4 node of a black node: its keys with those of its red children, and the black subtrees below."""
    parts = []
    for side in (t[2], t[3]):
        if side is not None and side[1] == "R":
            parts.append(([side[0]], [side[2], side[3]]))
        else:
            parts.append(([], [side]))
    keys = parts[0][0] + [t[0]] + parts[1][0]
    kids = [k for k in parts[0][1] + parts[1][1] if k is not None]
    return (keys, [merge(k) for k in kids])


assert inorder(TREE) == sorted(inorder(TREE))
assert TREE[1] == "B" and black_heights(TREE) == {3} and no_red_red(TREE)
B234 = merge(TREE)
assert B234 == ([10, 20], [([3, 6], []), ([13, 16], []), ([24, 27, 30], [])])

ALT = ("Left: a binary search tree whose nodes are black or red. The black root 20 has the red child 10 and the "
       "black child 27. 10 has the black children 6 and 13; 6 has the red child 3, 13 the red child 16, and 27 the "
       "red children 24 and 30. Right: the 2-3-4 tree with the root holding 10 and 20 and three leaves holding 3 "
       "and 6, 13 and 16, and 24, 27 and 30.")

DY, R = 0.48, 0.17
POS = {20: (1.55, 0), 10: (0.75, -DY), 27: (2.45, -DY), 6: (0.35, -2 * DY), 13: (1.15, -2 * DY),
       24: (2.1, -2 * DY), 30: (2.8, -2 * DY), 3: (0.05, -3 * DY), 16: (1.45, -3 * DY)}


def draw_rb(c, t):
    for u in (t[2], t[3]):
        if u is not None:
            c.segment(POS[t[0]], POS[u[0]], color="muted", width=style.CTRL)
            draw_rb(c, u)
    red = t[1] == "R"
    c.circle(POS[t[0]], R, color="accent" if red else "ink", width=style.CTRL,
             fill=tint("accent", 0.8) if red else "ink")
    c.label(POS[t[0]], str(t[0]), pos="center", size="scriptsize", color="ink" if red else "white")


def box(c, x, y, keys):
    w = 0.34 * len(keys)
    c.polygon([(x - w / 2, y - 0.17), (x + w / 2, y - 0.17), (x + w / 2, y + 0.17), (x - w / 2, y + 0.17)],
              color="ink", width=style.CTRL, fill="white")
    for i, k in enumerate(keys):
        c.label((x - w / 2 + 0.17 + 0.34 * i, y), str(k), pos="center", size="scriptsize")
        if i:
            c.segment((x - w / 2 + 0.34 * i, y - 0.17), (x - w / 2 + 0.34 * i, y + 0.17), color="muted",
                      width=style.CTRL)


@figure("d12-dst-red-black", size=(FULL * 0.9, 2.1), alt=ALT)
def red_black(c):
    draw_rb(c, TREE)
    root, leaves = B234
    rx, ry = 5.2, -0.5
    lx = [4.1, 5.2, 6.45]
    for x, (keys, _) in zip(lx, leaves):
        c.segment((rx, ry - 0.17), (x, ry - 0.95 + 0.17), color="muted", width=style.CTRL)
    box(c, rx, ry, root)
    for x, (keys, _) in zip(lx, leaves):
        box(c, x, ry - 0.95, keys)
