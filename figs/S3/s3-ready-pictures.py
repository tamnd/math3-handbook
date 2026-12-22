"""S3, front matter (Are you ready?), fig:s3-ready. Three pictures for the test: (a) base ten blocks for 346, (b) a clock at 4:35, (c) the coins 10, 10, 5, 2 and 1, worth 28, in two rows.

Method: (a) blocks() of the kit with 3 flats, 4 rods and 6 cubes; (b) clock() at 4:35, so the minute hand points to the 7; (c) one coin() for each value, 10, 10 and 5 in the top row and 2 and 1 in the bottom row. The code checks the sums of the answers.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import COIN_SIZE, blocks, check, clock, coin

COINS = (10, 10, 5, 2, 1)


def short_minute_hand(c, n0: int, k: float = 0.9):
    """Make the minute hand (the accent line from the centre) a little shorter, so its tip stops before the 7."""
    for it in c.items[n0:]:
        if it["kind"] == "path" and it.get("color") == "accent":
            pts = it["pts"]
            pts[1] = pts[0] + k * (pts[1] - pts[0])


ALT = ("(a) blocks: 3 big flats, 4 rods and 6 small cubes. (b) a clock: the short hand is between the 4 and the 5, "
       "and the long coloured hand points to the 7. (c) coins: 10, 10 and 5 in the top row, 2 and 1 in the bottom "
       "row.")


@figure("s3-ready-pictures", size=(FULL, 1.9), panels=3, ratios=(1.6, 0.85, 0.95), alt=ALT)
def ready(a, b, c):
    for p in (a, b, c):
        kid(p)
    blocks(a, 3, 4, 6, at=(0.0, 0.0), u=0.15)
    check("blocks", 3 * 100 + 4 * 10 + 6, 346)
    a.caption = "blocks"
    n0 = len(b.items)
    clock(b, 4, 35, r=1.45, size="footnotesize")
    short_minute_hand(b, n0)
    b.caption = "a clock"
    for row, vals in enumerate((COINS[:3], COINS[3:])):
        x = 0.0
        for v in vals:
            s = COIN_SIZE[v]
            coin(c, (x + s / 2, -row * 1.15), v, size="normalsize")
            x += s + 0.12
    check("coins", sum(COINS), 28)
    c.caption = "coins"
