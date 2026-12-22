"""P4, Chapter 4, fig:mixt-riffle. One riffle shuffle of 8 cards and its inverse.

The bits belong to the places of the new deck: 0 takes the next card of the top packet, 1 the next card of the bottom
packet. The inverse shuffle moves the cards with the bit 0 to the top and keeps the order inside each packet.
"""

from mhb.figlib import FULL, figure

BITS = [0, 1, 0, 0, 1, 1, 0, 1]
N = len(BITS)
CUT = BITS.count(0)
nxt, new = [1, CUT + 1], []
for b in BITS:
    new.append(nxt[b])
    nxt[b] += 1
assert new == [1, 5, 2, 3, 6, 7, 4, 8]
back = [c for c, b in zip(new, BITS) if b == 0] + [c for c, b in zip(new, BITS) if b == 1]
assert back == list(range(1, N + 1))
rising = 1 + sum(new.index(c + 1) < new.index(c) for c in range(1, N))
assert rising == 2

ALT = ("Two rows of 8 cards. The upper row is the deck 1 to 8, cut after the card 4 into a top packet in blue and a "
       "bottom packet in orange. Lines lead each card to its place in the lower row, 1 5 2 3 6 7 4 8, with "
       "the bits 0 1 0 0 1 1 0 1 below it. The lines of one packet do not cross each other.")


@figure("p4-mixt-riffle", size=(FULL, 1.9), aspect="equal", alt=ALT)
def riffle(c):
    top, low, r = 3.0, 0.0, 0.42
    w = 1.35

    def ux(card):
        return w * (card - 1) + (0.0 if card <= CUT else 0.7)

    def lx(i):
        return w * i + 0.35

    for card in range(1, N + 1):
        i = new.index(card)
        col = "series1" if card <= CUT else "series2"
        c.path([(ux(card), top - r), (lx(i), low + r)], color=col, width=0.8)
        for x, y in ((ux(card), top), (lx(i), low)):
            sq = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
            c.region(sq, color=col, k=0.85)
            c.path(sq, color=col, width=0.6, closed=True)
            c.label((x, y), str(card), pos="center", size="footnotesize")
        c.label((lx(i), low - r), str(BITS[i]), pos="below", size="footnotesize")
    c.text((-0.8, top), "old deck", pos="left", size="footnotesize")
    c.text((-0.8, low), "new deck", pos="left", size="footnotesize")
    c.text((-0.8, low - r - 0.35), "bits", pos="left", size="footnotesize")
