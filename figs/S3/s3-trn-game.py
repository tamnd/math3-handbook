"""S3, Chapter 4, fig:trn-game. Twin cards: (a) a pair of twins, 3 x 4 and 4 x 3; (b) two cards that are not twins, 2 x 5 and 5 x 3.

Method: a card is a white rounded rectangle with the fact in the middle. The code checks that the cards of (a) have the same factors and the cards of (b) do not.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import LINE, check

PAIRS = (((3, 4), (4, 3)), ((2, 5), (5, 3)))
W, H = 1.5, 1.0


def card(c, x, f):
    c.rounded_rect(x, 0, x + W, H, 0.12, color="ink", width=LINE, fill="white")
    c.label((x + W / 2, H / 2), rf"{f[0]} \times {f[1]}", pos="center")


ALT = ("Four white cards in a row, each with a multiplication. (a) twins: 3 times 4 and 4 times 3. (b) not twins: 2 "
       "times 5 and 5 times 3.")


@figure("s3-trn-game", size=(FULL, 1.3), panels=2, alt=ALT)
def game(a, b):
    for p, (f, g), want, cap in zip((a, b), PAIRS, (True, False), ("twins", "not twins")):
        kid(p)
        card(p, 0, f)
        card(p, W + 0.5, g)
        check(f"{f} and {g} are twins", sorted(f) == sorted(g), want)
        p.caption = cap
