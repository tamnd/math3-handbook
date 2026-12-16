"""D12, Chapter 2, fig:srt-build-heap. The heights of the nodes of a heap with 20 nodes, and the cost of building it.

The left panel is the tree of a heap with n = 20 nodes; the shade of a node shows its height, the length of the longest
path from it down to a leaf. The table on the right gives, for each height h, the number of nodes of height h and the
bound 2h on the comparisons of one sift-down from such a node. The method: the program computes the height of each
node from the tree, checks that the number of nodes of height at least h is floor(n/2^h), that the sum of the heights
is n minus the number of ones in the binary form of n (18 for n = 20), and that build-heap on 2000 random arrays of 20
keys never makes more than 2 * 18 = 36 comparisons.
"""

import random

from mhb.figlib import FULL, figure, style, tint

N = 20


def height(i, n=N):
    h = 0
    while 2 * i + 1 < n:
        i, h = 2 * i + 1, h + 1
    return h


H = [height(i) for i in range(N)]
for h in range(6):
    assert sum(1 for x in H if x >= h) == N // 2 ** h
assert sum(H) == N - bin(N).count("1") == 18
COUNT = [H.count(h) for h in range(max(H) + 1)]
assert COUNT == [10, 5, 3, 1, 1]


def sift_down(a, i, n):
    c = 0
    while True:
        l, r, big = 2 * i + 1, 2 * i + 2, i
        if l < n:
            c += 1
            big = l if a[l] > a[big] else big
        if r < n:
            c += 1
            big = r if a[r] > a[big] else big
        if big == i:
            return c
        a[i], a[big] = a[big], a[i]
        i = big


rnd = random.Random(3)
for _ in range(2000):
    a = [rnd.randrange(100) for _ in range(N)]
    c = sum(sift_down(a, i, N) for i in range(N // 2 - 1, -1, -1))
    assert c <= 2 * sum(H)
    assert all(a[(i - 1) // 2] >= a[i] for i in range(1, N))

ALT = ("Left: the tree of a heap with 20 nodes in five levels, the nodes shaded by height: the ten leaves are white, "
       "the five nodes of height 1 light, then three of height 2, one of height 3 and the root of height 4 darkest. "
       "Right: a table with the columns h, nodes and comparisons at most, with the rows 0, 10, 0; 1, 5, 10; 2, 3, 12; "
       "3, 1, 6; 4, 1, 8, and the total of 36 comparisons.")

W, DY, R = 6.0, 0.55, 0.16
SHADE = [0.0, 0.85, 0.65, 0.45, 0.25]


def depth(i):
    return (i + 1).bit_length() - 1


def pos(i):
    d = depth(i)
    return ((i - (2 ** d - 1) + 0.5) * W / 2 ** d, -d * DY)


@figure("d12-srt-build-heap", size=(FULL, 2.2), alt=ALT)
def build_heap(c):
    for i in range(1, N):
        c.segment(pos((i - 1) // 2), pos(i), color="muted", width=style.CTRL)
    for i in range(N):
        f = "white" if H[i] == 0 else tint("accent", SHADE[H[i]])
        c.circle(pos(i), R, color="ink", width=style.CTRL, fill=f)
        c.label(pos(i), str(H[i]), pos="center", size="scriptsize", color="ink" if H[i] < 3 else "white")
    x0, y0, dx, dy = W + 0.8, 0.15, 1.0, 0.42
    heads = [r"h", r"\text{nodes}", r"\le 2h \cdot \text{nodes}"]
    for k, t in enumerate(heads):
        c.label((x0 + k * dx * (1.0 if k < 2 else 1.0), y0), t, pos="center", size="footnotesize")
    c.segment((x0 - 0.35, y0 - 0.2), (x0 + 2 * dx + 0.75, y0 - 0.2), color="ink", width=style.CTRL)
    for h, m in enumerate(COUNT):
        y = y0 - (h + 1) * dy
        for k, t in enumerate([h, m, 2 * h * m]):
            c.label((x0 + k * dx, y), str(t), pos="center", size="footnotesize")
    y = y0 - (len(COUNT) + 1) * dy
    c.segment((x0 - 0.35, y + 0.2), (x0 + 2 * dx + 0.75, y + 0.2), color="ink", width=style.CTRL)
    c.label((x0, y), r"\text{sum}", pos="center", size="footnotesize")
    c.label((x0 + dx, y), str(N), pos="center", size="footnotesize")
    c.label((x0 + 2 * dx, y), str(sum(2 * h * m for h, m in enumerate(COUNT))), pos="center", size="footnotesize")
