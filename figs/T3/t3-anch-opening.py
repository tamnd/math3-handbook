"""T3, Chapter 4, fig:anch-opening. The primes 4k + 1 and 4k + 3 up to 200, and the difference of their numbers.

The program counts the primes up to 10000 and checks the table of Section 4.1 at 100, 1000 and 10000."""

from _ands import primes
from mhb.figlib import FULL, figure

N = 10000
one, three, diff, at = 0, 0, [0], {}
A, B, D = [(0, 0)], [(0, 0)], [(0, 0)]
for p in primes(N):
    a, b = one, three
    one, three = one + (p % 4 == 1), three + (p % 4 == 3)
    if p < 200:
        A += [(p, a), (p, one)] if one > a else []
        B += [(p, b), (p, three)] if three > b else []
    D += [(p, b - a), (p, three - one)] if (a, b) != (one, three) else []
    diff.append(three - one)
    at[p] = (one, three)
A, B, D = A + [(200, A[-1][1])], B + [(200, B[-1][1])], D + [(N, D[-1][1])]
assert at[97] == (11, 13) and at[997] == (80, 87) and at[9973] == (609, 619)
assert min(diff) == 0 and max(diff) == 19 and A[-1][1] == 21 and B[-1][1] == 24
ALT = ("Two panels. Left: two staircases for x from 0 to 200. The dashed one, for the primes 4k + 3, is above the solid "
       "one, for the primes 4k + 1, almost everywhere. They end at 24 and 21. Right: the difference for x from 0 to "
       "10000. It moves up and down between 0 and 19, and it ends at 10.")


@figure("t3-anch-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(0, 200, 0, 25, xlabel="x", ylabel="", xticks=[50, 100, 150, 200], yticks=[5, 10, 15, 20, 25], over=1.2,
           zero="0")
    a.curve(A, color="series1", width=1.1)
    a.curve(B, color="series2", width=1.0, dash="dashed")
    a.label((168, 13.2), "4k + 1", pos="center", size="footnotesize", color="series1")
    a.label((140, 22.3), "4k + 3", pos="center", size="footnotesize", color="series2")
    b.axes(0, N, 0, 20, xlabel="x", ylabel="", xticks=[2500, 5000, 7500, 10000], yticks=[5, 10, 15, 20], over=1.0,
           zero="0")
    b.curve(D, color="series1", width=0.6)
