"""S4, Chapter 1, fig:s4-mil-game. The board of the game "Land on ten thousand": a track from 0 to 10 000 with a
long tick at each thousand and a short tick at each hundred, two counters, and a die. On a turn a player rolls the
die and moves that many hundreds or that many thousands.

Method: the counters stand at 3500 (Ben) and 6200 (Kim); the code checks that both are on the track and on a
hundred.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import line, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import die, kid  # noqa: E402

PLAYERS = [("Ben", 3500), ("Kim", 6200)]
assert all(0 <= p <= 10_000 and p % 100 == 0 for _, p in PLAYERS)


@figure("s4-mil-game", size=(FULL, 1.5), alt="A track from 0 to 10 000 with a long tick at each thousand and a short tick at each hundred. Ben's counter is at 3500 and Kim's counter is at 6200. A die shows 4.")
def game(c):
    kid(c)
    X = line(c, 0, 10_000, 1000, 10.0 / 10_000, small=100, size="small", fmt=tex)
    for k, (name, p) in enumerate(PLAYERS):
        c.circle((X(p), 0.45), 0.18, color="ink", width=0.6, fill="accent" if k == 0 else "white")
        c.text((X(p), 0.85), name, pos="center", size="small")
    die(c, 4, at=(10.9, -0.3), size=0.7)
