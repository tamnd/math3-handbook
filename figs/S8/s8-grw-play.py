"""S8, Chapter 2, fig:grw-game and fig:grw-practice.

fig:grw-game: a round of "Build and guess": Kim builds steps 1, 2 and 3 of an L of tiles (3, 5, 7 tiles: a corner
tile and two arms of n), and a card asks for step 10.
fig:grw-practice: (a) square frames of tiles round a hole of 1, 2 and 3 (8, 12, 16 tiles); (b) rows of 1, 2 and 3
houses of matchsticks (6, 11, 16 sticks).

Method: the kit gives back the counts; the code checks them against 1 + 2 n, 4 n + 4 and 5 n + 1.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_grw import GROW, STAY, check, frame, house_row, tile

S = 0.3


def ell(c, n, at, s=S):
    """An L of tiles: a corner tile and arms of n tiles up and to the right."""
    count = tile(c, at[0], at[1], s, STAY)
    for k in range(1, n + 1):
        count += tile(c, at[0] + k * s, at[1], s, GROW)
        count += tile(c, at[0], at[1] + k * s, s, GROW)
    return count


@figure("s8-grw-game", size=(FULL, 1.8))
def game(c):
    kid(c)
    x = 0.0
    for n in (1, 2, 3):
        got = ell(c, n, (x, 0))
        check(f"L of step {n}", got, 1 + 2 * n)
        c.text((x + (n + 1) * S / 2, -0.1), f"step {n}", pos="below", size="normalsize")
        x += (n + 1) * S + 0.6
    x += 0.3
    c.rounded_rect(x, 0.0, x + 2.6, 1.2, 0.1, color="ink", width=0.7, fill="white")
    c.text((x + 1.3, 0.8), "Step 10:", size="normalsize")
    c.text((x + 1.3, 0.35), "how many tiles?", size="normalsize")


@figure("s8-grw-practice", size=(FULL, 3.2))
def practice(c):
    kid(c)
    x, y = 0.4, 1.6
    c.text((0, y + 0.6), "(a)", pos="center", size="normalsize")
    for n in (1, 2, 3):
        got = frame(c, n, at=(x, y), s=0.25, side=GROW, corner=GROW)
        check(f"frame {n}", got, 4 * n + 4)
        c.text((x + (n + 2) * 0.125, y - 0.1), f"step {n}", pos="below", size="normalsize")
        x += (n + 2) * 0.25 + 0.7
    x, y = 0.4, 0.0
    c.text((0, y + 0.6), "(b)", pos="center", size="normalsize")
    for n in (1, 2, 3):
        got = house_row(c, n, at=(x, y), s=0.62)
        check(f"houses {n}", got, 5 * n + 1)
        c.text((x + n * 0.31, y - 0.1), f"step {n}", pos="below", size="normalsize")
        x += n * 0.62 + 0.6
