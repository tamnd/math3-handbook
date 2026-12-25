"""C9, Chapter 8, fig:dsig-merkle. A Merkle tree over eight one-time public keys and the proof for key 6.

A diagram. The program computes the path from leaf 6 to the root and the siblings on it, and asserts that the
siblings are leaf 5, the node over leaves 7 and 8, and the node over leaves 1 to 4.
"""

from mhb.figlib import figure, tint

H = 3
LEAF = 6
# Nodes are (level, index), level 0 for the leaves with index 1..8; node (l, k) covers the leaves (k-1)*2^l+1..k*2^l.
PATH, SIBS = [], []
k = LEAF
for lev in range(H + 1):
    PATH.append((lev, k))
    if lev < H:
        SIBS.append((lev, k + 1 if k % 2 else k - 1))
    k = (k + 1) // 2
assert PATH[-1] == (H, 1)
assert SIBS == [(0, 5), (1, 4), (2, 1)]


def cover(lev, k):
    return (k - 1) * 2 ** lev + 1, k * 2 ** lev


assert [cover(*s) for s in SIBS] == [(5, 5), (7, 8), (1, 4)]

ALT = ("A binary tree with eight leaves pk 1 to pk 8 at the bottom and the root at the top. The path from pk 6 up to "
       "the root is drawn in the accent. Three nodes beside the path are shaded: the leaf pk 5, the node over leaves 7 "
       "and 8, and the node over leaves 1 to 4.")


def xy(lev, k):
    a, b = cover(lev, k)
    return ((a + b) / 2, 0.9 + 1.2 * lev)


@figure("c9-dsig-merkle", size=(4.4, 2.5), aspect="equal", alt=ALT)
def merkle(c):
    c.view(0.2, 8.8, -0.2, 4.6)
    for lev in range(1, H + 1):
        for k in range(1, 2 ** (H - lev) + 1):
            for ch in (2 * k - 1, 2 * k):
                on = (lev, k) in PATH and (lev - 1, ch) in PATH
                c.segment(xy(lev, k), xy(lev - 1, ch), color="accent" if on else "muted", width=1.0 if on else 0.5)
    for lev in range(H + 1):
        for k in range(1, 2 ** (H - lev) + 1):
            p = xy(lev, k)
            if (lev, k) in SIBS:
                c.circle(p, 0.32, color="ink", fill=tint("accent", 0.7))
            elif (lev, k) in PATH:
                c.circle(p, 0.32, color="accent", fill="white")
            else:
                c.circle(p, 0.32, color="muted", fill="white")
            if lev == 0:
                c.label((p[0], p[1] - 0.45), f"pk_{k}", pos="below", size="footnotesize",
                        color="accent" if k == LEAF else "ink")
    c.label((xy(H, 1)[0] + 0.45, xy(H, 1)[1]), "root", pos="right", math=False, size="footnotesize")
