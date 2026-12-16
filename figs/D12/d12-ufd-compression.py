"""D12, Chapter 5, fig:ufd-compression. A find with path compression on a path of five nodes.

The path is x_0, x_1, x_2, x_3, x_4 with the root x_4, and the subtree T_i hangs off x_i for i < 4. The program runs the
two loops of Algorithm alg:ufd-find on the parent array of the path: the first climbs to the root, the second sets the
parent of each node of the path to the root. It checks that afterwards each x_i with i < 4 is a child of x_4, that the
find returned x_4, that the ranks grow along the old path, and that the ranks do not change.
"""

from mhb.figlib import FULL, figure, style, tint

RANKS = [1, 2, 3, 5, 6]
parent = [1, 2, 3, 4, 4]
assert all(RANKS[i] < RANKS[parent[i]] for i in range(4))
before = parent[:]
root = 0
while parent[root] != root:
    root = parent[root]
x = 0
while parent[x] != root:
    parent[x], x = root, parent[x]
assert root == 4 and parent == [4, 4, 4, 4, 4] and before == [1, 2, 3, 4, 4]

R, DY = 0.17, 0.5
ALT = ("Two panels. On the left, a path of five circles x0 to x4 climbs from the bottom left to the root x4 at the "
       "top; the ranks 1, 2, 3, 5 and 6 are in the circles, and a small triangle T0 to T3 hangs below and to the "
       "right of each of x0 to x3. On the right, after the find, x0, x1, x2 and x3 sit in a row as children of the "
       "root x4, each with its triangle below it.")


def node(c, p, i, fill="white"):
    c.circle(p, R, color="ink", width=style.CTRL, fill=fill)
    c.label(p, str(RANKS[i]), pos="center", size="footnotesize")


def subtree(c, p, i, dx):
    x, y = p
    base = y - 0.95 * DY - 0.25
    pts = [(x + (0.7 * R if dx else 0), y - (0.7 if dx else 1) * R), (x + dx - 0.2, base), (x + dx + 0.2, base)]
    c.polygon(pts, fill=tint("accent", 0.85), color="muted", width=style.CTRL)
    c.label((x + dx, y - 0.95 * DY - 0.12), f"T_{i}", pos="center", size="scriptsize")


@figure("d12-ufd-compression", size=(FULL, 2.2), panels=2, alt=ALT)
def compression(left, right):
    pos = {i: (0.42 * i, i * DY) for i in range(5)}
    for i in range(4):
        left.segment(pos[i], pos[i + 1], color="ink", width=style.CTRL)
        subtree(left, pos[i], i, 0.26)
    for i in range(5):
        node(left, pos[i], i, tint("accent", 0.6) if i == 4 else "white")
        left.label(pos[i], f"x_{i}", pos="left", gap=9, size="footnotesize")
    top = (1.2, 2.2 * DY)
    for i in range(4):
        p = (i * 0.8, 1.0 * DY)
        right.segment(p, top, color="accent", width=style.VECTOR)
        subtree(right, p, i, 0.0)
        node(right, p, i)
        right.label(p, f"x_{i}", pos="left", gap=9, size="footnotesize")
    node(right, top, 4, tint("accent", 0.6))
    right.label(top, "x_4", pos="left", gap=9, size="footnotesize")
