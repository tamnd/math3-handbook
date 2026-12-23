"""G13, Chapter 8, fig:qcoh-ideal. The exact sequence of a closed subscheme with the supports of its three sheaves."""

import math

from mhb.figlib import FULL, figure, tint

W, H, STEP = 2.6, 1.7, 3.75
Z = [(0.2 + 2.2 * k / 60, 0.85 + 0.5 * math.sin(2 * math.pi * k / 60)) for k in range(61)]
assert all(0 < x < W and 0 < y < H for x, y in Z)

ALT = ("Three rectangles in a row with arrows between them, below them the sheaves I_Z, O_X and i_* O_Z with a zero at each end. "
       "The first two rectangles are shaded, the first with a dashed curve Z in it. The third is not shaded, and the curve Z in it is "
       "thick.")


@figure("g13-qcoh-ideal", size=(FULL, 1.55), alt=ALT)
def ideal(c):
    names = (r"\mathcal{I}_Z", r"\mathcal{O}_X", r"i_\ast\mathcal{O}_Z")
    low = -0.55
    for i, name in enumerate(names):
        x0 = STEP * i
        c.path([(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)], color="muted", width=0.7, closed=True,
               fill=tint("accent", 0.75) if i < 2 else None, dash=None if i < 2 else "dashed", layer=0)
        pts = [(x0 + x, y) for x, y in Z]
        if i == 0:
            for k in range(0, 60, 4):
                c.path(pts[k:k + 3], color="ink", width=0.8, layer=1)
        if i == 2:
            c.curve(pts, color="accent", width=2.4)
            c.label((x0 + 1.15, 1.25), "Z", pos="right", gap=6, size="footnotesize")
        c.label((x0 + W / 2, low), name, pos="center")
    c.label((STEP * 0 + 1.15, 1.25), "Z", pos="right", gap=6, size="footnotesize")
    c.label((-1.1, low), "0", pos="center")
    c.label((2 * STEP + W + 1.1, low), "0", pos="center")
    ends = [(-0.85, W / 2 - 0.45)] + [(STEP * i + W / 2 + 0.5, STEP * (i + 1) + W / 2 - (0.5 if i == 0 else 0.65)) for i in (0, 1)]
    ends.append((2 * STEP + W / 2 + 0.65, 2 * STEP + W + 0.85))
    for a, b in ends:
        c.arrow((a, low), (b, low), width=0.8)
