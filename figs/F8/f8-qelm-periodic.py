"""F8 Chapter 4, fig:qelm-periodic. A set of integers that is periodic at both ends.

The program computes the set from its formula and checks the period 6 on both sides with N = 5, as in the proposition.
"""

from mhb.figlib import FULL, figure


def member(x):
    return (x < -3 and x % 3 == 0) or x in (-2, 1, 2) or (5 < x and x % 2 != 0)


N, PERIOD = 5, 6
assert all(member(x) == member(x + PERIOD) for x in range(N + 1, 300))
assert all(member(x) == member(x + PERIOD) for x in range(-300, -N - PERIOD))
assert [x for x in range(-18, 19) if member(x)] == [-18, -15, -12, -9, -6, -2, 1, 2, 7, 9, 11, 13, 15, 17]

ALT = ("The integers from -18 to 18 on a line. The members of the set are full points: -18, -15, -12, -9, -6, then "
       "-2, 1, 2, then 7, 9, 11, 13, 15, 17. The other integers are small empty circles. Braces on the left and on "
       "the right mark pieces of length 6 in which the pattern repeats.")


@figure("f8-qelm-periodic", size=(FULL * 0.95, 1.2), alt=ALT)
def periodic(c):
    s = 0.3
    c.arrow((-19.3 * s, 0), (19.3 * s, 0), color="muted", width=0.5, both=True)
    for x in range(-18, 19):
        if member(x):
            c.point((x * s, 0), r=2.4, color="accent")
        else:
            c.point((x * s, 0), r=1.5, hollow=True, color="muted")
        if x % 6 == 0:
            c.label((x * s, 0), str(x), pos="below", size="scriptsize", gap=6)
    for lo in (-18, -12, 6, 12):
        c.brace(((lo - 0.4 + (0 if lo < 0 else 0)) * s, 0.28), ((lo + 5.4) * s, 0.28), "6", size="scriptsize", color="ink")
    c.text((0, 0.4), "no pattern", size="small", pos="above", gap=0)
