"""A15, Chapter 8, fig:pslq-partition. The 167 elements of PSL_2(7) other than 1 in the 57 subgroups of the partition."""

from itertools import product

from mhb.figlib import FULL, figure, tint


def act(m, x):
    u, v = (1, 0) if x == 7 else (x, 1)
    s, t = (m[0] * u + m[1] * v) % 7, (m[2] * u + m[3] * v) % 7
    return 7 if t == 0 else s * pow(t, -1, 7) % 7


ONE = tuple(range(8))
GROUP = {tuple(act(m, x) for x in range(8)) for m in product(range(7), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 7 == 1}
assert len(GROUP) == 168


def powers(g):
    out, h = [], g
    while h != ONE:
        out.append(h)
        h = tuple(g[x] for x in h)
    return frozenset(out)


CYCLIC = {powers(g) for g in GROUP if g != ONE}
MAXIMAL = [s for s in CYCLIC if not any(s < t for t in CYCLIC)]
KIND = {k: [s for s in MAXIMAL if all(sum(g[x] == x for x in range(8)) == k for g in s)] for k in (1, 2, 0)}
assert {k: (len(v), {len(s) for s in v}) for k, v in KIND.items()} == {1: (8, {6}), 2: (28, {2}), 0: (21, {3})}
assert all(sum(len(powers(g)) == 1 for g in s) == 1 for s in KIND[0]) and sum(len(s) for s in MAXIMAL) == 167
ALT = ("Three blocks of cells. Left: 8 cells in two columns, each with 6 dots. Middle: 28 cells in four columns, each with 2 dots. Right: 21 cells in three columns, "
       "each with 3 dots, and the middle dot of each cell is darker. Below the blocks are the products 8 times 6, 28 times 2 and 21 times 3.")


@figure("a15-pslq-partition", size=(FULL, 2.75), alt=ALT)
def partition(c):
    def cell(x, y, w, h):
        c.rounded_rect(x, y, x + w, y + h, 0.12, color="muted", width=0.7, fill=tint("accent", 0.88))
    d, top, u = 0.32, 7 * 0.72, 0.72
    for k in range(8):                       # two columns, four rows
        x, y, h = 1.4 * (k % 2), top - (k // 2 + 1) * 7 * u / 4, 7 * u / 4 - 0.12
        cell(x, y, 1.28, h)
        for i in range(6):
            c.point((x + 0.64 + 0.5 * d * (2 * (i % 2) - 1) * 1.3, y + h / 2 + (i // 2 - 1) * d * 1.05), r=2.0, color="accent")
    x1 = 3.7
    for k in range(28):                      # four columns, seven rows
        x, y = x1 + 1.0 * (k % 4), top - (k // 4 + 1) * u
        cell(x, y, 0.88, u - 0.12)
        for i in range(2):
            c.point((x + 0.44 + (i - 0.5) * d, y + (u - 0.12) / 2), r=2.0, color="accent")
    x2 = 8.6
    for k in range(21):                      # three columns, seven rows
        x, y = x2 + 1.32 * (k % 3), top - (k // 3 + 1) * u
        cell(x, y, 1.2, u - 0.12)
        for i in range(3):
            c.point((x + 0.6 + (i - 1) * d, y + (u - 0.12) / 2), r=2.8 if i == 1 else 2.0, color="ink" if i == 1 else "accent")
    for x, t in ((1.34, r"8 \cdot 6"), (x1 + 1.94, r"28 \cdot 2"), (x2 + 1.92, r"21 \cdot 3")):
        c.label((x, -0.38), t, pos="center", size="small")
