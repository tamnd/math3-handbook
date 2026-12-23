"""S3, Chapter 8, fig:bts-game. Closest to 100 with the cards 2, 3 and 6: (a) the card 3, the times sign and the cards 2 and 6 side by side, with = 78 under them; (b) the card 2, the times sign and the cards 6 and 3, with = 126 under them.

Method: a card is a rounded rectangle with its digit as a centred label; the two cards of the big number touch. The code checks that each panel uses the cards 2, 3 and 6 and that the products are 78 and 126.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import LINE, check

W, H = 0.62, 0.86


def card(c, x, d):
    c.rounded_rect(x, 0, x + W, H, 0.08, color="ink", width=LINE, fill="white")
    c.label((x + W / 2, H / 2), str(d), pos="center", size="Large")


def try_cards(c, small, tens, ones, product):
    check("cards", sorted((small, tens, ones)), [2, 3, 6])
    check("product", small * (10 * tens + ones), product)
    card(c, 0.0, small)
    c.label((W + 0.4, H / 2), r"\times", pos="center", size="Large")
    card(c, W + 0.8, tens)
    card(c, 2 * W + 0.8, ones)
    c.label(((3 * W + 0.8) / 2, -0.45), f"= {product}", pos="center", size="Large")


ALT = ("Two panels of number cards. (a) A card 3, a times sign, then the cards 2 and 6 touching to make 26, with "
       "equals 78 under them. (b) A card 2, a times sign, then the cards 6 and 3 touching to make 63, with equals "
       "126 under them.")


@figure("s3-bts-game", size=(FULL, 1.3), panels=2, alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    try_cards(a, 3, 2, 6, 78)
    try_cards(b, 2, 6, 3, 126)
