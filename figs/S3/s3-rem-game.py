"""S3, Chapter 7, fig:rem-game. Leftover race: (a) the card 23 and the die 4, so 23 / 4 = 5 r 3; (b) the track from 0 to 15, where Lan's counter hops from 4 to 7.

Method: the card is a rounded rectangle with its number, die() of the school kit; the track is a row of 16 squares numbered 0 to 15, counter() of the school kit on 7, and hop() of the kit over the squares. The code checks the remainder 3 and the move from 4 to 7.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import counter, die, kid

from s3kit import LINE, check, hop, squares

CARD, DIE, START = 23, 4, 4
U = 0.42


ALT = ("(a) the turn: a card with 23 and a die with 4 dots, and under them 23 divided by 4 equals 5 r 3. (b) the "
       "track: a row of 16 squares numbered 0 to 15; a hop labelled 3 goes from square 4 to square 7, where a "
       "counter sits.")


@figure("s3-rem-game", size=(FULL, 1.5), panels=2, ratios=(1, 2.2), alt=ALT)
def game(a, b):
    kid(a)
    kid(b, "normalsize")
    a.rounded_rect(-0.5, -0.7, 0.5, 0.7, 0.1, color="ink", width=LINE, fill="white")
    a.text((0.0, 0.0), str(CARD))
    die(a, DIE, at=(1.4, 0.0), size=1.0)
    a.label((0.7, -1.2), rf"{CARD} \div {DIE} = {CARD // DIE} \text{{ r }} {CARD % DIE}", pos="center")
    rest = CARD % DIE
    check("remainder", rest, 3)
    for k in range(16):
        squares(b, 1, 1, at=(k * U, 0.0), u=U, fill="white")
        b.label((k * U + U / 2, -U - 0.05), str(k), pos="below", size="footnotesize")
    end = START + rest
    counter(b, (end * U + U / 2, -U / 2), 0.15)
    hop(b, START * U + U / 2, end * U + U / 2, y=0.05, label="3")
    check("Lan moves to", end, 7)
    a.caption = "the turn"
    b.caption = "the track"
