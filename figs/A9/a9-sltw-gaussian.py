"""A9, Chapter 2, fig:sltw-gaussian. The partitions in a 3 by 3 box, in columns by size."""

from mhb.figlib import FULL, figure, tint

A = B = 3
PARTS = sorted((p, q, r) for p in range(B + 1) for q in range(p + 1) for r in range(q + 1))
COLS = [sorted((x for x in PARTS if sum(x) == s), reverse=True) for s in range(A * B + 1)]
assert [len(k) for k in COLS] == [1, 1, 2, 3, 3, 3, 3, 2, 1, 1] and len(PARTS) == 20

U, DX, DY = 0.17, 0.78, 0.78
ALT = ("The twenty partitions with at most 3 parts, each at most 3, drawn as shaded cells in a 3 by 3 box. The columns are "
       "the sizes 0 to 9, with 1, 1, 2, 3, 3, 3, 3, 2, 1, 1 partitions. The weights below go from 9 to -9 in steps of 2.")


@figure("a9-sltw-gaussian", size=(FULL, 1.9), alt=ALT)
def gaussian(c):
    for s, col in enumerate(COLS):
        x0 = s * DX
        for r, part in enumerate(col):
            y0 = r * DY                                 # the lower left corner of the box
            for i, row in enumerate(part):
                for j in range(row):
                    x, y = x0 + j * U, y0 + (A - 1 - i) * U
                    c.polygon([(x, y), (x + U, y), (x + U, y + U), (x, y + U)], fill=tint("accent", 0.55),
                              color="ink", width=0.3)
            w, h = B * U, A * U
            c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="muted", width=0.4)
        mid = x0 + B * U / 2
        c.label((mid, -0.24), str(s), pos="center", size="footnotesize")
        c.label((mid, -0.52), str(A * B - 2 * s), pos="center", size="footnotesize", color="muted")
    c.text((-0.62, -0.24), "size", pos="center", size="footnotesize")
    c.text((-0.62, -0.52), "weight", pos="center", size="footnotesize", color="muted")
