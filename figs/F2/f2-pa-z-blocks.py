"""F2, Chapter 10, fig:pa-z-blocks. Three blocks of a nonstandard model, around d, c and c + c. Each block is a copy
of Z: every element has a successor and a predecessor in the same block.

The program checks that the blocks are disjoint and drawn in the order d < c < c + c.
"""

from mhb.figlib import FULL, figure

H_IN = 0.75
BLOCKS = [("d", 2.1), ("c", 6.6), ("c+c", 11.1)]
STEP, HALF = 0.5, 1.35
assert all(BLOCKS[i][1] + HALF < BLOCKS[i + 1][1] - HALF for i in range(len(BLOCKS) - 1))

ALT = ("Three blocks on a horizontal line, around d, c and c plus c. Each block shows five points on a light bar: "
       "its centre, labelled d, c or c plus c above, and the points at offsets minus 2, minus 1, plus 1 and plus 2 "
       "from it, labelled below, with dots at both ends. Between the blocks, dots show that more blocks lie "
       "between them.")

OFFS = [(-2, "-2"), (-1, "-1"), (0, ""), (1, "+1"), (2, "+2")]


@figure("f2-pa-z-blocks", size=(FULL, H_IN), alt=ALT)
def z_blocks(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.05
    for name, x in BLOCKS:
        c.segment((x - HALF, y), (x + HALF, y), color="light", width=2.0)
        for j, s in OFFS:
            lab = name if j == 0 else s
            c.point((x + STEP * j, y), color="accent" if j == 0 else "ink", r=1.5)
            c.label((x + STEP * j, y), lab, pos="above" if j == 0 else "below",
                    size="scriptsize" if j else "footnotesize", color="accent" if j == 0 else "muted")
        c.label((x - HALF - 0.1, y), r"\cdots", pos="left", size="scriptsize", gap=0.5)
        c.label((x + HALF + 0.1, y), r"\cdots", pos="right", size="scriptsize", gap=0.5)
    for a, b in zip(BLOCKS, BLOCKS[1:]):
        m = 0.5 * (a[1] + b[1])
        for dx in (-0.3, 0, 0.3):
            c.point((m + dx, y), r=0.9, color="muted")
