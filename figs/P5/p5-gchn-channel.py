"""P5, Chapter 10, fig:gchn-channel. The Gaussian channel at 40 places: signal, noise and output.

The signal is drawn from the normal law with the variance 4 and the noise from the normal law with the variance 1, by
random.Random(35). The program checks that the mean squares of the 40 numbers are near 4 and 1.
"""

import random

from mhb.figlib import FULL, figure

N = 40
R = random.Random(35)
SIGNAL = [R.gauss(0, 2) for _ in range(N)]
NOISE = [R.gauss(0, 1) for _ in range(N)]
OUTPUT = [x + z for x, z in zip(SIGNAL, NOISE)]
POWER = [sum(v * v for v in row) / N for row in (SIGNAL, NOISE)]
assert 3.2 < POWER[0] < 4.8 and 0.8 < POWER[1] < 1.2, POWER
TOP = max(abs(v) for row in (SIGNAL, NOISE, OUTPUT) for v in row)
assert TOP < 6.5, TOP

ALT = ("Three rows, one above the other, each with a horizontal line and 40 vertical bars with a dot at the end. Bars go "
       "up for positive numbers and down for negative ones. The top row is the signal x with bars of the size of about 2. "
       "The middle row is the noise z with bars of about half this size. The bottom row is their sum y, which follows "
       "the signal roughly, with visible changes at most places.")


@figure("p5-gchn-channel", size=(FULL, 2.8), aspect="auto", alt=ALT)
def channel(c):
    for base, row, name, colour in ((24, SIGNAL, "x_i", "accent"), (12, NOISE, "z_i", "muted"),
                                    (0, OUTPUT, "y_i", "ink")):
        c.segment((0, base), (N + 1, base), color="muted", width=0.5)
        for i, v in enumerate(row, 1):
            c.segment((i, base), (i, base + v), color=colour, width=1.0)
        c.scatter([(i, base + v) for i, v in enumerate(row, 1)], color=colour, r=1.1)
        c.label((0, base), name, pos="left", color=colour)
        for s in (-4, 4):
            c.tick((0, base + s), (1, 0))
            c.label((0, base + s), str(s), pos="left", size="footnotesize")
        c.segment((0, base - 5.6), (0, base + 5.6), color="muted", width=0.5)
