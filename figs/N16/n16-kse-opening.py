"""N16, Chapter 8, fig:kse-opening. The number of words of length n that carry 99 percent of the mass, for two coins.

The words of a coin are taken in the order of falling probability, with whole numbers for the counts. The program
asserts the value 2^62.86 for the coin (0.9, 0.1) at n = 100 and 2^531.5 at n = 1000.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def words(p, n, mass=Fr(99, 100)):
    """The least number of words of length n with the given mass, for a coin that shows 1 with probability p."""
    have, count, c = Fr(0), 0, 1
    for j in range(n + 1):
        one = p ** j * (1 - p) ** (n - j)
        if have + c * one >= mass:
            return count + math.ceil((mass - have) / one)
        have, count = have + c * one, count + c
        c = c * (n - j) // (j + 1)
    return count


H = -(0.1 * math.log2(0.1) + 0.9 * math.log2(0.9))
assert abs(math.log2(words(Fr(1, 10), 100)) - 62.86) < 0.01
assert abs(math.log2(words(Fr(1, 10), 1000)) - 531.5) < 0.05
NS = [1] + list(range(5, 201, 5))
FAIR = [(n, math.log2(words(Fr(1, 2), n))) for n in NS]
BIASED = [(n, math.log2(words(Fr(1, 10), n))) for n in NS]
assert all(y > H * n for n, y in BIASED[1:])

ALT = ("Two rising curves against the length n from 0 to 200, on a logarithmic scale. The curve of the fair coin is a "
       "straight line up to 2 to the power 200. The curve of the other coin rises to about 2 to the power 117, a "
       "little above a dashed line with the slope 0.469.")


@figure("n16-kse-opening", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 212, 0, 215, xlabel="n", ylabel="", xticks=[50, 100, 150, 200], yticks=[50, 100, 150, 200],
           yticklabels=["2^{50}", "2^{100}", "2^{150}", "2^{200}"], over=0.0)
    c.polyline(FAIR, color="ink", width=1.2)
    c.polyline(BIASED, color="accent", width=1.4)
    c.segment((0, 0), (200, 200 * H), color="muted", width=0.9, dash="dashed")
    c.label((120, 119), r"(\tfrac12, \tfrac12)", pos="above left", size="footnotesize")
    c.label((140, BIASED[NS.index(140)][1]), "(0.9, 0.1)", pos="above left", size="footnotesize", color="accent")
    c.label((160, 160 * H), "2^{0.469 n}", pos="below right", size="footnotesize", color="muted")
