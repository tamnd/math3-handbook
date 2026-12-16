"""D12, Chapter 4, fig:dst-rotation. A right rotation at y and the left rotation at x that undoes it.

Left: the node y with the left child x; x has the subtrees A and B, and y has the right subtree C. Right: after the
right rotation at y, x is on top with the left subtree A and the right child y, and y has the subtrees B and C. The
in-order sequence A x B y C is the same on both sides (prop:dst-rotation). The method: the program represents the two
trees as nested tuples, performs the rotation on the left tree, compares the result with the right tree, and checks
that the in-order sequences agree.
"""

from mhb.figlib import FULL, figure, style, tint

LEFT = ("y", ("x", "A", "B"), "C")
RIGHT = ("x", "A", ("y", "B", "C"))


def rotate_right(t):
    y, (x, a, b), cc = t
    return (x, a, (y, b, cc))


def rotate_left(t):
    x, a, (y, b, cc) = t
    return (y, (x, a, b), cc)


def inorder(t):
    return [t] if isinstance(t, str) else inorder(t[1]) + [t[0]] + inorder(t[2])


assert rotate_right(LEFT) == RIGHT and rotate_left(RIGHT) == LEFT
assert inorder(LEFT) == inorder(RIGHT) == ["A", "x", "B", "y", "C"]

ALT = ("Left: a node y on top with the left child x and a triangle C on its right; x has the triangles A and B "
       "below it. Right: x on top with the triangle A on its left and the right child y; y has the triangles B and "
       "C. An arrow to the right is marked right rotation at y, and an arrow to the left is marked left rotation "
       "at x. Under both trees is the sequence A x B y C.")

R = 0.19


def tri(c, p, name):
    x, y = p
    c.polygon([(x, y), (x - 0.3, y - 0.62), (x + 0.3, y - 0.62)], color="ink", width=style.CTRL,
              fill=tint("accent", 0.88))
    c.label((x, y - 0.4), name, pos="center", size="footnotesize")


def node(c, p, name):
    c.circle(p, R, color="ink", width=style.CTRL, fill="white")
    c.label(p, name, pos="center", size="footnotesize")


@figure("d12-dst-rotation", size=(FULL * 0.85, 2.0), alt=ALT)
def rotation(c):
    y, x = (1.3, 0), (0.75, -0.6)
    a, b, cc = (0.35, -1.2), (1.15, -1.2), (1.8, -0.6)
    for p, q in [(y, x), (x, a), (x, b), (y, cc)]:
        c.segment(p, q, color="muted", width=style.CTRL)
    tri(c, a, "A"), tri(c, b, "B"), tri(c, cc, "C")
    node(c, y, "y"), node(c, x, "x")
    X, Y = (4.6, 0), (5.15, -0.6)
    A, B, C = (4.1, -0.6), (4.75, -1.2), (5.55, -1.2)
    for p, q in [(X, A), (X, Y), (Y, B), (Y, C)]:
        c.segment(p, q, color="muted", width=style.CTRL)
    tri(c, A, "A"), tri(c, B, "B"), tri(c, C, "C")
    node(c, X, "x"), node(c, Y, "y")
    c.arrow((2.45, -0.3), (3.55, -0.3), color="ink", width=style.CTRL)
    c.label((3.0, -0.3), r"\text{right rotation at } y", pos="above", size="footnotesize", gap=3)
    c.arrow((3.55, -0.85), (2.45, -0.85), color="ink", width=style.CTRL)
    c.label((3.0, -0.85), r"\text{left rotation at } x", pos="below", size="footnotesize", gap=3)
    c.label((1.1, -2.05), r"A \; x \; B \; y \; C", pos="center", size="footnotesize")
    c.label((4.85, -2.05), r"A \; x \; B \; y \; C", pos="center", size="footnotesize")
