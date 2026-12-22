"""S2, Chapter 3, fig:head-game-100. The cards of the game Pairs that make 100: 16 cards face down in 2 rows, and two cards turned over, 35 and 65.

Method: 16 rounded cards; the backs have a tint and a small pattern, the two open cards show their numbers. The code checks that the 16 numbers of the game make 8 pairs of 100 and that the two open cards make 100.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, tint

CARDS = (10, 20, 30, 40, 50, 50, 60, 70, 80, 90, 15, 85, 25, 75, 35, 65)
OPEN = {3: 35, 12: 65}
W, H, GX, GY = 1.3, 1.65, 0.3, 0.3


ALT = ("16 cards in 2 rows of 8. 14 cards lie face down; two are turned over, 35 in the top row and 65 in the "
       "bottom row.")


@figure("s2-head-game-100", size=(FULL, 1.55), alt=ALT)
def game(c):
    kid(c)
    rest = sorted(CARDS)
    check("pairs", all(a + b == 100 for a, b in zip(rest, reversed(rest))), True)
    check("open pair", sum(OPEN.values()), 100)
    check("open cards are cards", all(v in CARDS for v in OPEN.values()), True)
    for i in range(16):
        r, q = divmod(i, 8)
        x, y = q * (W + GX), -r * (H + GY)
        if i in OPEN:
            c.rounded_rect(x, y - H, x + W, y, 0.12, color="ink", width=1.0, fill="white")
            c.label((x + W / 2, y - H / 2), str(OPEN[i]), pos="center", size="Large")
        else:
            c.rounded_rect(x, y - H, x + W, y, 0.12, color="ink", width=0.8, fill=tint("accent", 0.6))
            c.rounded_rect(x + 0.15, y - H + 0.15, x + W - 0.15, y - 0.15, 0.08, color="white", width=0.8)
