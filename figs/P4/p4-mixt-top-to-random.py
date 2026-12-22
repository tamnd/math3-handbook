"""P4, Chapter 4, fig:mixt-top-to-random. The card that started at the bottom rises to the top.

A simulation of the top-to-random shuffle of 8 cards. The marked card B starts at the bottom. The cards below it are
in uniform order at each time.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, SEED = 8, 11
rng = np.random.default_rng(SEED)
deck, decks, first = list(range(1, N + 1)), [], None
decks.append(list(deck))
while deck[0] != N:
    top = deck.pop(0)
    deck.insert(int(rng.integers(N)), top)
    decks.append(list(deck))
first = len(decks) - 1
top = deck.pop(0)
deck.insert(int(rng.integers(N)), top)
decks.append(list(deck))
TAU = first + 1
assert TAU == 23, TAU
below = [N - 1 - d.index(N) for d in decks[:-1]]
assert below[0] == 0 and below[-1] == N - 1 and all(b - a in (0, 1) for a, b in zip(below, below[1:]))

ALT = ("The deck of 8 cards at the times 0 to 23, one column for each time with the top card at the top. The card 8, "
       "marked in dark blue, starts at the bottom and rises by one place at some of the steps. The cards below it are "
       "shaded. It is at the top at time 22, and it goes to a random place in step 23.")


@figure("p4-mixt-top-to-random", size=(FULL, 2.0), aspect="equal", alt=ALT)
def top_to_random(c):
    for t, d in enumerate(decks):
        k = d.index(N)
        for i, card in enumerate(d):
            y = N - 1 - i
            sq = [(t, y), (t + 1, y), (t + 1, y + 1), (t, y + 1)]
            if card == N:
                c.region(sq, color="series1", k=0.5)
            elif i > k or t == TAU:
                c.region(sq, color="series1", k=0.88)
            c.path(sq, color="light", width=0.4, closed=True)
            c.label((t + 0.5, y + 0.5), str(card), pos="center", size="scriptsize")
    for t in (0, 5, 10, 15, TAU):
        c.label((t + 0.5, 0), str(t), pos="below", size="footnotesize")
    c.label((TAU + 1.1, 0), r"t", pos="below right", size="footnotesize")
