"""D5, Chapter 3, fig:hgol-opening. The [7,4] code as three circles, with a word that has one error.

The circle of the check 2^i holds the positions j whose binary digit i is 1, as in eq:hamming-matrix of A1. So
position 7 lies in all circles, 3, 5 and 6 in two, and 1, 2 and 4 in one. The word is 0110111. The program checks that
the circles 1 and 4 hold an odd number of 1s and the circle 2 an even number, that position 5 is the only one in
exactly those two circles, that the word becomes a codeword when bit 5 changes, and that each bit is drawn inside
exactly the right circles.
"""

from math import cos, dist, radians, sin

from mhb.figlib import figure, tint

WORD = "0110111"
CHECKS = (1, 2, 4)
SETS = {k: [j for j in range(1, 8) if j & k] for k in CHECKS}
PARITY = {k: sum(int(WORD[j - 1]) for j in SETS[k]) % 2 for k in CHECKS}
assert PARITY == {1: 1, 2: 0, 4: 1}
assert [j for j in range(1, 8) if all((j & k > 0) == (PARITY[k] == 1) for k in CHECKS)] == [5]
FIXED = "0110011"
assert all(sum(int(FIXED[j - 1]) for j in SETS[k]) % 2 == 0 for k in CHECKS)

R = 1.6
ANGLE = {1: 150, 2: 270, 4: 30}
CENTER = {k: (cos(radians(a)), sin(radians(a))) for k, a in ANGLE.items()}


def place(j):
    ks = [k for k in CHECKS if j & k]
    x, y = (sum(CENTER[k][i] for k in ks) / len(ks) for i in (0, 1))
    if len(ks) == 1:
        return 1.65 * x, 1.65 * y
    return (2.1 * x, 2.1 * y) if len(ks) == 2 else (0.0, 0.0)


PLACE = {j: place(j) for j in range(1, 8)}
assert all((dist(PLACE[j], CENTER[k]) < R) == (j in SETS[k]) for j in PLACE for k in CHECKS)

ALT = ("Three overlapping circles with seven bits. The circles of the checks 1 and 4 are marked odd, and the circle of "
       "the check 2 is marked even. Position 7 in the middle holds 1. Position 5, in the circles 1 and 4 only, holds "
       "a 1 with a tinted disc around it. Position 3 holds 1, position 6 holds 1, position 2 holds 1, and the "
       "positions 1 and 4 hold 0.")


@figure("d5-hgol-opening", size=(4.6, 2.9), alt=ALT)
def opening(c):
    c.circle(PLACE[5], 0.36, color="accent", width=0.8, fill=tint("accent", 0.75))
    for k in CHECKS:
        c.circle(CENTER[k], R, color="accent" if PARITY[k] else "ink", width=1.3 if PARITY[k] else 0.8)
    for j, (x, y) in PLACE.items():
        c.label((x, y + 0.04), WORD[j - 1], pos="center", gap=0)
        c.label((x + 0.2, y - 0.16), str(j), pos="center", size="scriptsize", color="muted", gap=0)
    c.text((CENTER[1][0] - 1.7, 0.9), "check 1: odd", pos="left", size="footnotesize", color="accent")
    c.text((CENTER[4][0] + 1.7, 0.9), "check 4: odd", pos="right", size="footnotesize", color="accent")
    c.text((1.55, -1.75), "check 2: even", pos="right", size="footnotesize")
