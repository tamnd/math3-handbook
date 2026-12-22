"""T2, Chapter 8, fig:qfld-euler. The values n^2 + n + 41 for n from 0 to 45.

The program tests the values with trial division. The first 40 are primes, and the values that are not prime are those
at n = 40, 41 and 44.
"""

from mhb.figlib import FULL, figure


def prime(m):
    return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))


VALUES = [n * n + n + 41 for n in range(46)]
assert [n for n, v in enumerate(VALUES) if not prime(v)] == [40, 41, 44]
assert VALUES[40] == 41 ** 2 and VALUES[41] == 41 * 43 and VALUES[39] == 1601

ALT = ("Points on a parabola over n from 0 to 45, with heights from 41 to 2111. The points from 0 to 39 are filled. The "
       "points at 40, 41 and 44 are hollow, and those at 42, 43 and 45 are filled.")


@figure("t2-qfld-euler", size=(FULL, 2.7), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 45, 0, 21, xlabel="n", ylabel="n^2 + n + 41", xticks=(10, 20, 30, 40), yticks=(5, 10, 15, 20),
           yticklabels=("500", "1000", "1500", "2000"), over=1.2)
    for n, v in enumerate(VALUES):
        if prime(v):
            c.point((n, v / 100), color="accent", r=1.7)
        else:
            c.point((n, v / 100), color="ink", hollow=True, r=2.3)
    c.label((40, VALUES[40] / 100), r"41^2", pos="below right", size="footnotesize", gap=4)
