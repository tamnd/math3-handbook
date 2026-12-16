"""F2, Chapter 10, fig:pa-opening. The order of a countable nonstandard model of PA: the standard numbers 0, 1, 2, ...
first, then blocks, each a copy of Z, around d, c, 2c and c^2, with the blocks ordered like Q.

The program checks that the blocks are drawn in the order d < c < 2c < c^2, for a sample nonstandard c, and that
they do not overlap.
"""

from mhb.figlib import FULL, figure

H_IN = 1.25
# Blocks: (label, centre in cm). For a sample value c = 1000 the elements are ordered d = c/2 < c < 2c < c^2.
C = 1000
BLOCKS = [(r"d", 5.4, C // 2), (r"c", 7.6, C), (r"2c", 9.8, 2 * C), (r"c^2", 12.0, C * C)]
HALF = 0.85
assert [b[2] for b in BLOCKS] == sorted(b[2] for b in BLOCKS)
assert all(BLOCKS[i][1] + HALF < BLOCKS[i + 1][1] - HALF for i in range(len(BLOCKS) - 1))

ALT = ("A horizontal line. On the left, filled points 0, 1, 2, 3, 4 followed by dots, with a brace labelled N, the "
       "standard part. To the right, four short blocks of evenly spaced points with dots at both ends, around the "
       "elements d, c, 2c and c squared, each a copy of Z. A brace over the blocks says: copies of Z, ordered like Q. "
       "Small dots between the blocks show that more blocks lie between any two.")


@figure("f2-pa-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.0
    c.segment((0.2, y), (W - 0.1, y), color="light", width=0.5)
    for k in range(5):
        c.point((0.4 + 0.55 * k, y), label=rf"{k}", pos="below", size="footnotesize")
    c.label((3.3, y), r"\cdots", pos="center", size="footnotesize")
    c.brace((0.3, y + 0.25), (3.0, y + 0.25), label=r"\mathbb{N}", size="footnotesize")
    for name, x, _ in BLOCKS:
        for j in (-2, -1, 0, 1, 2):
            c.point((x + 0.3 * j, y), color="accent" if j == 0 else "ink", r=1.4)
        c.label((x - HALF, y), r"\cdots", pos="center", size="scriptsize")
        c.label((x + HALF, y), r"\cdots", pos="center", size="scriptsize")
        c.label((x, y), name, pos="below", size="footnotesize", color="accent")
    for a, b in zip(BLOCKS, BLOCKS[1:]):
        m = 0.5 * (a[1] + b[1])
        c.point((m, y), r=0.6, color="muted")
    c.point((0.5 * (3.3 + BLOCKS[0][1] - HALF), y), r=0.6, color="muted")
    c.brace((BLOCKS[0][1] - HALF, y + 0.25), (BLOCKS[-1][1] + HALF, y + 0.25),
            label=r"\text{copies of } \mathbb{Z} \text{, ordered like } \mathbb{Q}", size="footnotesize")
