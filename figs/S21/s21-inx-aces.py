"""S21, Chapter 6, fig:inx-aces (01-inx-complement.md).

Lan counts hands of 5 cards with at least one ace as "choose an ace, then 4 other cards from 51": 4 * C(51, 4) =
999 600. The hand A of spades, A of hearts, K of clubs, 7 of diamonds, 3 of clubs comes out twice: once with the
ace of spades first, once with the ace of hearts first. The right count is C(52, 5) - C(48, 5) = 886 656.
"""
from math import comb

from mhb.figlib import FULL, figure, tint

assert 4 * comb(51, 4) == 999_600 and comb(52, 5) - comb(48, 5) == 886_656

HAND = ["A\\spadesuit", "A\\heartsuit", "K\\clubsuit", "7\\diamondsuit", "3\\clubsuit"]
ROWS = [(0, [1, 2, 3, 4]), (1, [0, 2, 3, 4])]  # (index of the first ace, indices of the other four cards)
for first, rest in ROWS:
    assert sorted([first] + rest) == list(range(5))
W, H = 0.7, 0.9


def card(c, x, y, text, first):
    c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, color="ink",
                   fill=tint("accent", 0.5) if first else None)
    c.label((x, y), "\\mathrm{" + text[0] + "}" + text[1:], pos="center", size="small")


@figure("s21-inx-aces", size=(FULL * 0.85, 2.3), alt="Two rows of five cards. Top row: the ace of spades is shaded as the first ace, then the ace of hearts, king of clubs, 7 of diamonds and 3 of clubs as the other four cards. Bottom row: the ace of hearts is shaded as the first ace, then the ace of spades, king of clubs, 7 of diamonds and 3 of clubs. Both rows give the same hand.")
def aces(c):
    for r, (first, rest) in enumerate(ROWS):
        y = 1.4 - 1.4 * r
        card(c, 0, y, HAND[first], True)
        for k, i in enumerate(rest):
            card(c, 1.4 + 0.85 * k, y, HAND[i], False)
    c.text((0, 2.0), "first ace", pos="center", size="footnotesize")
    c.text((2.68, 2.0), "4 other cards", pos="center", size="footnotesize")
    c.brace((5.0, 1.4 + H / 2), (5.0, -H / 2), "\\text{the same hand}")
