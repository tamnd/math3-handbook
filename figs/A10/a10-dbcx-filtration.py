"""A10, Chapter 9, fig:dbcx-filtration. A filtered complex with three layers.

The program lists the blocks of the differential and checks that none of them goes to an earlier layer.
"""

from mhb.figlib import FULL, figure

LAYERS, DEGREES = 3, 4
BLOCKS = [(p, r) for p in range(LAYERS) for r in range(LAYERS) if r >= p]
assert len(BLOCKS) == 6 and all(p <= r < LAYERS for p, r in BLOCKS)

ALT = ("Four columns, the terms of a complex in the degrees 0 to 3. Each column has three blocks, the layers 0, 1 and "
       "2 from top to bottom, in stronger tints. Arrows go from each block to the blocks of the next column in the "
       "same layer and in the layers below it. A brace joins the layers 1 and 2 of the last column as F^1 C.")
W, H, DX = 1.5, 0.95, 3.3
TINT = (0.9, 0.78, 0.62)


def mid(p):
    return -(p + 0.5) * H


@figure("a10-dbcx-filtration", size=(FULL, 2.2), alt=ALT)
def filtration(c):
    for n in range(DEGREES):
        for p in range(LAYERS):
            x, y = n * DX, -p * H
            c.region([(x, y), (x + W, y), (x + W, y - H), (x, y - H)], color="accent", k=TINT[p], edge="ink", width=0.6)
        c.label((n * DX + W / 2, 0.1), f"C^{n}", pos="above")
        if n + 1 < DEGREES:
            for p, r in BLOCKS:
                q0, q1 = (n * DX + W + 0.08, mid(p)), ((n + 1) * DX - 0.08, mid(r) + 0.17 * (r - p))
                c.arrow(q0, q1, color="ink" if p == r else "muted", width=0.9 if p == r else 0.6)
    for p in range(LAYERS):
        c.text((-0.2, mid(p)), f"layer {p}", pos="left", size="small")
    x = (DEGREES - 1) * DX + W + 0.15
    c.brace((x, -H - 0.05), (x, -3 * H + 0.05), "F^1C", size="small")
