"""P7, Chapter 7, fig:dnkc-shells. The loss c d^2 of the mean and the noise omega(d) / sqrt(n) for omega(d) = sqrt(d), in units
in which both are 1 at the distance 1/r_n. The program checks that the loss is larger from there on.
"""

import math

from mhb.figlib import WIDE, figure

LINES = [1, 2, 4, 8]
TOP, END = 9.0, 9.0


def loss(d):
    return d * d


def noise(d):
    return math.sqrt(abs(d))


assert loss(1) == noise(1) == 1
assert all(loss(1 + 0.01 * i) > noise(1 + 0.01 * i) for i in range(1, 800))
RIGHT = [END * (i / 90) ** 2 for i in range(91)]
NOISE = [(-d, noise(d)) for d in reversed(RIGHT)] + [(d, noise(d)) for d in RIGHT[1:]]
LOSS = [(-3 + 0.05 * i, loss(-3 + 0.05 * i)) for i in range(121)]

ALT = ("A solid parabola and a dashed curve that is steep near 0 and then flat, both 0 in the middle. Vertical lines stand at the "
       "distances 1, 2, 4 and 8 on both sides. The two curves meet at the first line, and outside it the parabola is higher.")


@figure("p7-dnkc-shells", size=(WIDE * 1.06, 2.2), aspect="auto", alt=ALT)
def shells(c):
    for d in LINES:
        for s in (-d, d):
            c.segment((s, 0), (s, TOP), color="muted", width=0.5)
    c.arrow((-END - 0.4, 0), (END + 0.6, 0), width=0.5)
    for s in [-8, -4, -2, -1, 0, 1, 2, 4, 8]:
        c.tick((s, 0), (0, 1))
        c.label((s, 0), str(s), pos="below", size="footnotesize", gap=2.6)
    c.label((END + 0.6, 0), "r_n (\\theta - \\theta_0)", pos="above", size="footnotesize", gap=3)
    c.curve(LOSS)
    c.curve(NOISE, color="ink", width=0.9, dash="dashed")
