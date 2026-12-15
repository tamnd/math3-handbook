"""S20, Chapter 3, fig:gau-rows (01-gau-story.md).

The sum 1 + 2 + ... + 9 in a row of boxes, the same sum backwards in a second row, and the column sums, all 10,
in a third row. Twice the sum is 9 * 10 = 90.
"""
from mhb.figlib import FULL, figure

N = 9
top = list(range(1, N + 1))
bot = list(range(N, 0, -1))
cols = [p + q for p, q in zip(top, bot)]
assert cols == [N + 1] * N and sum(top) == sum(bot) == 45 and sum(cols) == 90


@figure("s20-gau-rows", size=(FULL, 1.45), alt="Three rows of nine boxes. The first row holds 1 to 9, the second row holds 9 down to 1, and the third row holds the column sums, which are all 10. On the left the rows are named S, S and 2S; on the right they add up to 45, 45 and 9 times 10, which is 90.")
def rows(c):
    W, H = 1.0, 0.8
    for i in range(N):
        x = i * W
        c.region([(x, 2 * H), (x + W, 2 * H), (x + W, 3 * H), (x, 3 * H)], color="accent", k=0.85, edge="ink")
        c.region([(x, H), (x + W, H), (x + W, 2 * H), (x, 2 * H)], color="accent", k=0.65, edge="ink")
        c.region([(x, -0.25), (x + W, -0.25), (x + W, 0.55), (x, 0.55)], color="muted", k=0.92, edge="ink")
        c.label((x + W / 2, 2.5 * H), str(top[i]), pos="center", size="small")
        c.label((x + W / 2, 1.5 * H), str(bot[i]), pos="center", size="small")
        c.label((x + W / 2, 0.15), str(cols[i]), pos="center", size="small")
    for y, s, r in ((2.5 * H, "S", "= 45"), (1.5 * H, "S", "= 45"), (0.15, "2S", "= 9 \\cdot 10 = 90")):
        c.label((-0.15, y), s, pos="left", size="small")
        c.label((N * W + 0.15, y), r, pos="right", size="small")
