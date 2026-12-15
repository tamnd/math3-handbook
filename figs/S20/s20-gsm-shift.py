"""S20, Chapter 5, fig:gsm-shift (01-gsm-formula.md).

The terms of S_5 = 3 + 6 + 12 + 24 + 48 in boxes on the top row, and the terms of 2 S_5 = 6 + 12 + ... + 96 on the
bottom row, shifted one box to the right so that equal terms stand in one column. The four shared columns are light
and joined by dashed lines; only 3 (top left) and 96 (bottom right) are left, and 2 S_5 - S_5 = 96 - 3 = 93.
"""
from mhb.figlib import FULL, figure

top = [3 * 2 ** k for k in range(5)]
bot = [2 * t for t in top]
assert top == [3, 6, 12, 24, 48] and bot == [6, 12, 24, 48, 96]
assert top[1:] == bot[:-1] and sum(bot) - sum(top) == bot[-1] - top[0] == 93 and sum(top) == 93
W, Y1, Y0 = 1.1, 1.0, 0.0


@figure("s20-gsm-shift", size=(FULL * 0.95, 1.5), alt="Two rows of boxes. The top row, marked S5, holds 3, 6, 12, 24, 48. The bottom row, marked 2 S5, holds 6, 12, 24, 48, 96 and starts one box further right. Equal numbers stand above each other and are joined by dashed lines. Only 3 at the top left and 96 at the bottom right have no partner. On the right: 2 S5 minus S5 equals 96 minus 3, which is 93.")
def shift(c):
    s = 0.34
    def box(x, y, t, odd):
        c.region([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="accent",
                 k=0.4 if odd else 0.88, edge="ink", width=0.6)
        c.label((x, y), str(t), pos="center", size="small")
    for k, t in enumerate(top):
        box(k * W, Y1, t, k == 0)
    for k, t in enumerate(bot):
        box((k + 1) * W, Y0, t, k == 4)
    for k in range(1, 5):
        c.path([(k * W, Y1 - s), (k * W, Y0 + s)], color="muted", dash="dashed", width=0.6)
    for k in range(4):
        c.label(((k + 0.5) * W, Y1), "+", pos="center", size="small")
        c.label(((k + 1.5) * W, Y0), "+", pos="center", size="small")
    c.label((-0.55, Y1), "S_5 =", pos="left", size="small")
    c.label((W - 0.55, Y0), "2S_5 =", pos="left", size="small")
    c.label((5 * W + 0.6, 0.5), r"2S_5 - S_5 = 96 - 3 = 93", pos="right", size="small")
