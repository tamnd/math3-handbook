"""D2, Chapter 1, fig:invol-cycle-lemma. The seven rotations of a word with four steps up and three steps down.

A word w_1 ... w_7 in U = +1 and D = -1 with four letters U has the sum 1. Its rotation by r is w_(r+1) ... w_7 w_1
... w_r. The cycle lemma says that exactly one rotation has all its partial sums positive. The method: the program
computes the partial sums of each rotation of the word UDDUUDU, checks that exactly one rotation is good (by r = 3, the word UUDUUDD),
that the good rotation is U followed by a Dyck path, and that every one of the 35 words with four U and three D has
exactly one good rotation. Each rotation is drawn as a walk from height 0; the good one is coloured.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

WORD = "UDDUUDU"


def steps(w):
    return [1 if s == "U" else -1 for s in w]


def good(w):
    h = 0
    for x in steps(w):
        h += x
        if h <= 0:
            return False
    return True


def rotations(w):
    return [w[r:] + w[:r] for r in range(len(w))]


def is_dyck(w):
    h = 0
    for x in steps(w):
        h += x
        if h < 0:
            return False
    return h == 0


for ups in combinations(range(7), 4):
    w = "".join("U" if i in ups else "D" for i in range(7))
    assert sum(good(v) for v in rotations(w)) == 1
ROTS = rotations(WORD)
GOOD = [r for r, v in enumerate(ROTS) if good(v)]
assert GOOD == [3] and ROTS[3] == "UUDUUDD" and is_dyck(ROTS[3][1:])

S, GX = 0.1, 0.76
ALT = ("Seven small walks side by side, the rotations of the word UDDUUDU. Each starts at height 0 on a grey base line "
       "and takes seven steps up or down, ending at height 1. Six of them touch or cross the base line after the "
       "start. The fourth, UUDUUDD, stays above the base line after its first step and is coloured.")


@figure("d2-invol-cycle-lemma", size=(FULL, 1.05), alt=ALT)
def cycle(c):
    for r, w in enumerate(ROTS):
        x0 = r * GX
        c.segment((x0 - 0.03, 0), (x0 + 7 * S + 0.03, 0), color="muted", width=style.CTRL)
        pts, h = [(x0, 0)], 0
        for i, x in enumerate(steps(w)):
            h += x
            pts.append((x0 + (i + 1) * S, h * S))
        hot = r in GOOD
        c.polyline(pts, color="accent" if hot else "ink", width=style.CURVE if hot else style.VECTOR)
        c.text((x0 + 3.5 * S, -0.32), w, pos="center", size="scriptsize", color="accent" if hot else "ink")
