"""D12, Chapter 4, fig:dst-bst-delete. Deleting a key with two children from a binary search tree.

The tree is built by inserting 50, 30, 70, 20, 40, 60, 80, 65, 62, 67. The key 50 at the root has two children. Its
successor 60 is the leftmost node of its right subtree and has no left child. The deletion (alg:dst-bst-delete) puts
60 in the place of 50 and links the right subtree of 60, with root 65, to the former parent 70 of 60. The method: the
program performs the insertions and the deletion, and checks that the in-order sequence of the result is the sorted
list without 50 and that the heights before and after are 4 and 3.
"""

from mhb.figlib import FULL, figure, style, tint


def insert(t, k):
    if t is None:
        return [k, None, None]
    i = 1 if k < t[0] else 2
    t[i] = insert(t[i], k)
    return t


def delete(t, k):
    if t is None:
        return None
    if k < t[0]:
        t[1] = delete(t[1], k)
    elif k > t[0]:
        t[2] = delete(t[2], k)
    elif t[1] is None:
        return t[2]
    elif t[2] is None:
        return t[1]
    else:
        y = t[2]
        while y[1] is not None:
            y = y[1]
        t[0] = y[0]
        t[2] = delete(t[2], y[0])
    return t


def inorder(t):
    return [] if t is None else inorder(t[1]) + [t[0]] + inorder(t[2])


def height(t):
    return -1 if t is None else 1 + max(height(t[1]), height(t[2]))


KEYS = [50, 30, 70, 20, 40, 60, 80, 65, 62, 67]
BEFORE = None
for k in KEYS:
    BEFORE = insert(BEFORE, k)
AFTER = None
for k in KEYS:
    AFTER = insert(AFTER, k)
AFTER = delete(AFTER, 50)
assert inorder(AFTER) == sorted(set(KEYS) - {50})
assert height(BEFORE) == 4 and height(AFTER) == 3

ALT = ("Two binary search trees. Left, before: root 50 with children 30 and 70; 30 has 20 and 40; 70 has 60 and 80; "
       "60 has the right child 65, which has 62 and 67. The root 50 and its successor 60 are marked. Right, after: "
       "root 60 with children 30 and 70; 70 now has the left child 65 with 62 and 67, and the right child 80.")

DY, R = 0.5, 0.17


def place(t, d, pos, rank):
    if t is None:
        return
    place(t[1], d + 1, pos, rank)
    pos[t[0]] = (rank[0] * 0.36, -d * DY)
    rank[0] += 1
    place(t[2], d + 1, pos, rank)


def draw(c, t, dx, marks):
    pos = {}
    place(t, 0, pos, [0])
    pos = {k: (x + dx, y) for k, (x, y) in pos.items()}

    def edges(u):
        for v in (u[1], u[2]):
            if v is not None:
                c.segment(pos[u[0]], pos[v[0]], color="muted", width=style.CTRL)
                edges(v)

    edges(t)
    for k, p in pos.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill=marks.get(k, "white"))
        c.label(p, str(k), pos="center", size="scriptsize")
    return pos


@figure("d12-dst-bst-delete", size=(FULL * 0.9, 2.3), alt=ALT)
def bst_delete(c):
    a = draw(c, BEFORE, 0, {50: tint("accent", 0.55), 60: tint("accent", 0.85)})
    b = draw(c, AFTER, 4.4, {60: tint("accent", 0.85), 65: tint("accent", 0.85)})
    c.arrow((3.45, -0.9), (4.15, -0.9), color="ink", width=style.CTRL)
    c.label((3.8, -0.9), r"\text{delete } 50", pos="above", size="footnotesize", gap=3)
    c.label((a[50][0], 0.25), r"\text{before}", pos="above", size="footnotesize")
    c.label((b[60][0], 0.25), r"\text{after}", pos="above", size="footnotesize")
