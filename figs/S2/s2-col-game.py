"""S2, Chapter 6, fig:col-game. The game Closest to 1000: Lan's six digit cards 2, 3, 4, 5, 6 and 8, and the sum that she makes with them, 538 + 462 = 1000, with three carries.

Method: six rounded rectangles for the cards, then columns() of the kit with the carries over the tens, the hundreds and the thousands. The code checks that the two numbers use each card once, and that the sum is 1000.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, check, columns

CARDS = (2, 3, 4, 5, 6, 8)


ALT = ("(a) Lan's cards: six digit cards in two rows, 2, 3, 4 and 5, 6, 8. (b) Lan's sum: 538 plus 462 in columns, "
       "with small carried 1s over the tens, the hundreds and the thousands, and 1000 under the line.")


@figure("s2-col-game", size=(FULL * 0.8, 2.3), panels=2, ratios=(1.3, 1), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    for k, d in enumerate(CARDS):
        x, y = (k % 3) * 0.95, -(k // 3) * 1.25
        a.rounded_rect(x, y, x + 0.75, y + 1.05, 0.08, color="ink", width=0.8, fill=FILL)
        a.rounded_rect(x + 0.08, y + 0.08, x + 0.67, y + 0.97, 0.06, color=None, fill="white")
        a.text((x + 0.375, y + 0.52), str(d), size="Large")
    a.caption = "Lan's cards"
    check("cards", sorted("538" + "462"), sorted("".join(map(str, CARDS))))
    check("sum", 538 + 462, 1000)
    columns(b, ["538", "462"], "+", "1000", carries={1: "1", 2: "1", 3: "1"}, ncols=4)
    b.caption = "Lan's sum"
