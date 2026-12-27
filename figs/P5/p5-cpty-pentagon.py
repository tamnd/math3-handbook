"""P5, Chapter 7, fig:cpty-pentagon. The typewriter with five keys and five safe words of length 2.

The key i prints i or i + 1 modulo 5. The program checks that the five words (i, 2i) cannot be confused, and that no six
words of length 2 are pairwise safe, by a search over all sets.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint


def outputs(word):
    return set(itertools.product(*[(x, (x + 1) % 5) for x in word]))


SAFE = [(i, 2 * i % 5) for i in range(5)]
assert SAFE == [(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)]
WORDS = list(itertools.product(range(5), repeat=2))
CLASH = {(a, b) for a in WORDS for b in WORDS if a != b and outputs(a) & outputs(b)}
assert all((a, b) not in CLASH for a in SAFE for b in SAFE)


def largest(words):
    """The largest number of pairwise safe words in a list."""
    if not words:
        return 0
    first, rest = words[0], words[1:]
    return max(largest(rest), 1 + largest([w for w in rest if (first, w) not in CLASH]))


assert largest(WORDS) == 5
SHADED = outputs((1, 2))
assert SHADED == {(1, 2), (1, 3), (2, 2), (2, 3)}
assert all(not SHADED & outputs(w) for w in SAFE if w != (1, 2))

ALT = ("Left: a regular pentagon with the corners 0 to 4 in a circle. Right: a grid of 25 words, with both "
       "letters from 0 to 4. The words (0, 0), (1, 2), (2, 4), (3, 1) and (4, 3) have large dots, and the other 20 "
       "have small rings. A shaded square "
       "contains the four words with the first letter 1 or 2 and the second letter 2 or 3.")


@figure("p5-cpty-pentagon", size=(FULL, 2.3), panels=2, alt=ALT)
def pentagon(a, b):
    turn = [math.radians(90 - 72 * i) for i in range(5)]
    corners = [(1.6 * math.cos(t), 1.6 * math.sin(t)) for t in turn]
    a.polygon(corners, color="ink", width=0.9)
    for i, (x, y) in enumerate(corners):
        a.point((x, y), color="accent", r=2.4)
        a.label((x, y), str(i), pos=90 - 72 * i, gap=5)
    b.polygon([(0.65, 1.65), (2.35, 1.65), (2.35, 3.35), (0.65, 3.35)], fill=tint("accent", 0.8), color="accent",
              width=0.6)
    for x, y in WORDS:
        if (x, y) in SAFE:
            b.point((x, y), color="accent", r=3)
        else:
            b.point((x, y), color="ink", hollow=True, r=1.4)
    for i in range(5):
        b.label((i, -0.35), str(i), pos="below", size="footnotesize", gap=1)
        b.label((-0.35, i), str(i), pos="left", size="footnotesize", gap=1)
    b.label((4.5, -0.35), "x_1", pos="below right", size="footnotesize", gap=1)
    b.label((-0.35, 4.5), "x_2", pos="above left", size="footnotesize", gap=1)
    a.caption = "keys that can be confused"
    b.caption = "words of length 2"
