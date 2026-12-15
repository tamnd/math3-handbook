"""T1, Chapter 11, fig:prt-cost. The time to test a number of k digits by trial division and by Miller-Rabin.

A model, not a measurement. A computer word holds 19 decimal digits, so a number of k digits fills w = k/19 words,
and the computer makes 10^9 word operations a second. Trial division tries the odd numbers up to sqrt(n), about
10^(k/2)/2 of them, at w word operations each. One Miller-Rabin base needs about log2 n = 3.32 k squarings modulo n,
at 2 w^2 word operations each; the plot counts 20 bases. The y-axis is log10 of the time in seconds, with the lines
of one second, one year and the age of the universe (4.4 × 10^17 seconds). The program checks that trial division
passes one year near 30 digits and the age of the universe near 53 digits, and that Miller-Rabin stays below a
second up to 1000 digits.
"""

import math

from mhb.figlib import FULL, figure

RATE = 1e9


def trial(k):
    return k / 2 + math.log10(k / 19 / 2 / RATE)


def mr(k):
    w = k / 19
    return math.log10(20 * 3.32 * k * 2 * w * w / RATE)


YEAR, UNIVERSE = math.log10(3.156e7), math.log10(4.4e17)
assert trial(30) < YEAR + 0.2 and trial(52) < UNIVERSE < trial(54)
assert mr(1000) < 0 and mr(100) < -3

ALT = ("A plot of log10 of the time in seconds against the number of digits, from 10 to 1000 on a logarithmic "
       "scale. The trial division line rises steeply and passes one year near 30 digits and the age of the universe "
       "near 53 digits. The Miller-Rabin curve stays low, from about a millionth of a second at 10 digits to about a "
       "third of a second at 1000 digits.")


@figure("t1-prt-cost", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.axes(1, 3.05, -7, 20, xlabel=r"\text{digits}", ylabel=r"\log_{10} \text{seconds}", xticks=[1, 2, 3],
           xticklabels=["10", "100", "1000"], yticks=[-5, 0, 5, 10, 15, 20], origin=(1, -7), zero="", over=0.12)
    for y, name in [(0, "one second"), (YEAR, "one year"), (UNIVERSE, "age of the universe")]:
        c.segment((1, y), (3.05, y), color="light", width=0.5, dash="dashed")
        c.label((3.05, y), name, pos="right", size="tiny", math=False, color="muted")
    xs = [1 + i / 100 for i in range(0, 206)]
    c.curve([(x, mr(10 ** x)) for x in xs], color="series1", width=0.9)
    tx = [x for x in xs if trial(10 ** x) <= 20]
    c.curve([(x, trial(10 ** x)) for x in tx], color="series2", width=0.9)
    c.label((tx[-1], 20), "trial division", pos="right", size="scriptsize", math=False, color="series2")
    c.label((2.3, mr(10 ** 2.3)), "Miller-Rabin, 20 bases", pos="below right", size="scriptsize", math=False,
            color="series1")
