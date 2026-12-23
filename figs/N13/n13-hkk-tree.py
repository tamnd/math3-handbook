"""N13, Chapter 12, fig:hkk-tree. Trees of Perron for k = 2, 4 and 6 from an equilateral triangle, with the ratio k^(-1/(2k-1)).

The program computes the areas by horizontal lines and checks the numbers of the caption.
"""

import math

from mhb.figlib import FULL, figure

H, TOP = math.sqrt(3) / 2, 0.5


def tree(k):
    n, ratio = 2 ** k, k ** (-1 / (2 * k - 1))
    move, base, size = [0.0] * n, 1 / n, 1
    while size < n:
        for left in range(0, n, 2 * size):
            s = left / n + base - 2 * (1 - ratio) * base - (left + size) / n
            for j in range(left + size, left + 2 * size):
                move[j] += s
        base, size = 2 * ratio * base, 2 * size
    return [[(j / n + m, 0), ((j + 1) / n + m, 0), (TOP + m, H)] for j, m in enumerate(move)]


def area(tris, lines=2000):         # in multiples of the area of the first triangle
    total = 0.0
    for q in range(lines):
        t, end = (q + 0.5) / lines, -9.0
        for a, b in sorted(((1 - t) * p[0] + t * r[0], (1 - t) * s[0] + t * r[0]) for p, s, r in tris):
            if b > end:
                total += b - max(a, end)
                end = b
    return 2 * total / lines


TREES = {k: tree(k) for k in (2, 4, 6)}
AREA = {2: "0.534", 4: "0.360", 6: "0.280"}
for k, want in AREA.items():
    assert abs(area(TREES[k]) - float(want)) < 6e-4

ALT = ("Three shaded shapes with a dashed equilateral triangle around each. The first consists of 4 triangles that overlap, the second "
       "of 16 and the third of 64. They look like a tree with a wide lower part and many thin tips at the top, and they become smaller "
       "from left to right.")


@figure("n13-hkk-tree", size=(FULL * 0.95, 1.9), panels=3, share=True, alt=ALT)
def trees(*panels):
    for c, k in zip(panels, (2, 4, 6)):
        c.path([(0, 0), (1, 0), (TOP, H)], color="muted", width=0.6, dash="dashed", closed=True)
        for t in TREES[k]:
            c.region(t, color="accent", k=0.55)
        for t in TREES[k]:
            c.path(t, color="accent", width={2: 0.6, 4: 0.35, 6: 0.15}[k], closed=True)
        c.caption = f"$k = {k}$, area ${AREA[k]}$"
