"""D1, Chapter 7, fig:gf-bijections. A binary tree, its Dyck path and its bracketing, which match.

The tree T has a root with a left and a right child. Its word is w(T) = U w(L) D w(R), which gives the Dyck path
UUDDUD. Hanging a leaf on each empty place of T gives four leaves a, b, c, d, read from left to right, and the
bracketing (ab)(cd) of the product abcd. The method: the program computes w(T) and the bracketing by the two
recursions of the text and checks them against the strings drawn.
"""

from mhb.figlib import WIDE, figure, style

T = ((None, None), (None, None))


def word(t):
    return "" if t is None else "U" + word(t[0]) + "D" + word(t[1])


def bracket(t, leaves):
    if t is None:
        return leaves.pop(0)
    left = bracket(t[0], leaves)
    right = bracket(t[1], leaves)
    return f"({left}{right})"


W = word(T)
assert W == "UUDDUD"
B = bracket(T, list("abcd"))
assert B == "((ab)(cd))"

ALT = ("Three panels. Left: a binary tree with a root and two children, drawn with filled dots, and four hollow "
       "leaves labelled a, b, c and d hanging from the empty places. Middle: the Dyck path up, up, down, down, up, "
       "down. Right: the bracketing (ab)(cd) of the product abcd.")


@figure("d1-catalan-bijections", size=(WIDE, 1.55), alt=ALT)
def bijections(c):
    root, l, r = (0.9, 0.9), (0.45, 0.5), (1.35, 0.5)
    leaves = [(0.2, 0.1), (0.7, 0.1), (1.1, 0.1), (1.6, 0.1)]
    for p in (l, r):
        c.segment(root, p, color="ink", width=style.VECTOR)
    for k, q in enumerate(leaves):
        c.segment(l if k < 2 else r, q, color="muted", width=style.CTRL, dash="dashed")
        c.point(q, color="muted", hollow=True, r=2.2)
        c.label(q, "abcd"[k], pos="below", size="footnotesize")
    for p in (root, l, r):
        c.point(p, color="accent", r=2.8)
    c.text((0.9, -0.32), "a binary tree", pos="center", size="footnotesize")
    S, x0 = 0.3, 2.6
    pts, h = [(x0, 0.05)], 0
    for i, s in enumerate(W):
        h += 1 if s == "U" else -1
        pts.append((x0 + (i + 1) * S, 0.05 + h * S))
    c.segment((x0 - 0.05, 0.05), (x0 + 6 * S + 0.05, 0.05), color="muted", width=style.CTRL)
    c.polyline(pts, color="accent", width=style.VECTOR)
    for p in pts:
        c.point(p, color="accent", r=1.4)
    c.text((x0 + 3 * S, -0.32), f"the Dyck path {W}", pos="center", size="footnotesize")
    c.label((5.6, 0.35), r"(ab)(cd)", pos="center")
    c.text((5.6, -0.32), "the bracketing of abcd", pos="center", size="footnotesize")
    c.arrow((1.85, 0.4), (2.45, 0.4), color="muted", width=style.CTRL)
    c.arrow((4.65, 0.4), (5.1, 0.4), color="muted", width=style.CTRL)
