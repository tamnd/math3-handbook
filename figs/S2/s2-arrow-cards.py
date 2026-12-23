"""S2, Chapter 1, fig:arrow-cards. Place value cards: (a) the cards 200, 40 and 6; (b) the same cards laid on top of each other, right edges together, read as 246.

Method: each card is a box of one cell for each digit, at a fixed cell width; in (b) the cards are drawn from the longest to the shortest with their right edges at the same x and a small step down, so each shorter card covers the zeros of the card under it, and only the digits that are not covered are written. The code checks that the digits seen in (b) read 246 = 200 + 40 + 6.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import FILL, check

CW, CH = 0.62, 0.9
PARTS = (200, 40, 6)


def card(c, right, y, n, fill, show=None):
    """A card with the digits of n; show is the number of digits from the left that are seen (all by default)."""
    s = str(n)
    left = right - len(s) * CW
    c.rounded_rect(left - 0.08, y, right + 0.08, y + CH, 0.08, color="ink", width=0.8, fill=fill)
    for k, ch in enumerate(s[:show]):
        c.label((left + (k + 0.5) * CW, y + CH / 2), ch, pos="center", size="Large")


ALT = ("(a) Three cards in a row, showing 200, 40 and 6. (b) The same three cards laid on top of each other with "
       "their right edges together, so the digits that show read 2, 4, 6.")


@figure("s2-arrow-cards", size=(WIDE, 1.35), panels=2, ratios=(1.25, 0.8), alt=ALT)
def cards(a, b):
    kid(a)
    kid(b)
    x = 0.0
    for n in PARTS:
        x += len(str(n)) * CW + 0.16
        card(a, x - 0.08, 0.0, n, "white")
        x += 0.45
    a.caption = "three cards"
    seen = {}
    for k, n in enumerate(PARTS):
        nxt = len(str(PARTS[k + 1])) if k + 1 < len(PARTS) else 0
        card(b, 0.0, -0.14 * k, n, FILL if k == 1 else "white", show=len(str(n)) - nxt)
        for j, ch in enumerate(reversed(str(n))):
            seen[j] = ch
    check("the digits seen", int("".join(seen[j] for j in (2, 1, 0))), sum(PARTS))
    b.caption = "on top of each other"
