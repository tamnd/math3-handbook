"""S21, Chapter 6, fig:inx-opening (index.md).

One draw of Secret Santa with five friends. The friends stand in a row above, the cards with their names lie in the
same order below, and an arrow goes from each friend to the card that friend draws. The draw is a derangement: no
arrow goes straight down. Of the 5! = 120 draws, 44 are derangements.
"""
from itertools import permutations

from mhb.figlib import FULL, figure, tint

NAMES = ["Ana", "Ben", "Chi", "Dan", "Eva"]
DRAW = [1, 0, 3, 4, 2]  # Ana gets Ben, Ben gets Ana, Chi gets Dan, Dan gets Eva, Eva gets Chi
assert sorted(DRAW) == list(range(5)) and all(DRAW[i] != i for i in range(5))
assert sum(1 for p in permutations(range(5)) if all(p[i] != i for i in range(5))) == 44

GAP, TOP, BOT = 1.6, 1.6, 0.0


@figure("s21-inx-opening", size=(FULL * 0.85, 1.9), alt="Five friends, Ana, Ben, Chi, Dan and Eva, in a row. Below them five cards with the same names in the same order. Arrows go from Ana to the card Ben, from Ben to Ana, from Chi to Dan, from Dan to Eva and from Eva to Chi. No arrow goes to the card with the same name.")
def opening(c):
    for i, name in enumerate(NAMES):
        x = i * GAP
        c.circle((x, TOP), 0.42, color="ink", fill=tint("accent", 0.8))
        c.text((x, TOP), name, size="small")
        c.rounded_rect(x - 0.45, BOT - 0.3, x + 0.45, BOT + 0.3, 0.08, color="ink")
        c.text((x, BOT), name, size="small")
    for i, j in enumerate(DRAW):
        c.arrow((i * GAP, TOP - 0.45), (j * GAP, BOT + 0.33), color="accent")
    c.text((-0.75, TOP), "friends", pos="left", size="footnotesize", color="muted")
    c.text((-0.75, BOT), "cards", pos="left", size="footnotesize", color="muted")
