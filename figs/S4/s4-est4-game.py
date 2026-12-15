"""S4, Chapter 11, fig:s4-est4-game. The game "Which one is right?": a card with 38 x 24 and three answer cards,
91, 912 and 9120. Only one is right, and an estimate finds it fast: 38 x 24 is about 40 x 20 = 800.

Method: the wrong answers come from the right one by taking off a digit and by putting on a 0; the code checks that
only 912 is 38 x 24 and that it is nearest to 800.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, card  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ANSWERS = [91, 912, 9120]
assert [a for a in ANSWERS if a == 38 * 24] == [912]
assert min(ANSWERS, key=lambda a: abs(a - 800)) == 912


@figure("s4-est4-game", size=(FULL, 1.1), alt="A card that says 38 times 24, and three answer cards: 91, 912 and 9120.")
def game(c):
    kid(c)
    card(c, 0.0, 0.0, "38 \\times 24", w=1.6, fill=FILL)
    c.label((2.0, 0.3), "?", pos="center", size="large")
    for k, a in enumerate(ANSWERS):
        card(c, 2.4 + k * 1.4, 0.0, str(a), w=1.15)
