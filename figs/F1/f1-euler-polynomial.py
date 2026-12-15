"""F1, Chapter 3, fig:pf-euler. The values of n^2 + n + 41 for n from 0 to 40.

Each value is a dot over n. The values for n from 0 to 39 are primes, drawn filled; the value 1681 = 41 * 41 for
n = 40 is not, drawn hollow in the accent. The program tests each value by trial division.
"""

from mhb.figlib import FULL, figure, tint


def is_prime(m):
    return m >= 2 and all(m % d for d in range(2, int(m ** 0.5) + 1))


VALUES = [n * n + n + 41 for n in range(41)]
assert all(is_prime(v) for v in VALUES[:40])
assert VALUES[40] == 41 * 41 and not is_prime(VALUES[40])

ALT = ("A plot with n from 0 to 40 on the horizontal axis and the value of n squared plus n plus 41 from 0 to 1700 on "
       "the vertical axis. Forty filled dots rise on a parabola from 41 to 1601; they are all primes. The last dot, "
       "at n equal to 40 with value 1681, is hollow and marked 41 times 41.")

SX, SY = 0.115, 1 / 680


@figure("f1-euler-polynomial", size=(FULL, 2.3), alt=ALT)
def euler(c):
    c.axes(0, 42 * SX, 0, 1750 * SY, xlabel="n", ylabel=r"n^2 + n + 41",
           xticks=[k * 10 * SX for k in range(5)], xticklabels=[str(10 * k) for k in range(5)],
           yticks=[k * 500 * SY for k in range(4)], yticklabels=[str(500 * k) for k in range(4)])
    for n, v in enumerate(VALUES):
        p = (n * SX, v * SY)
        if n < 40:
            c.point(p, color="ink", r=1.4)
        else:
            c.point(p, color="accent", hollow=True, r=2.2)
    c.label((40 * SX, VALUES[40] * SY), r"1681 = 41 \cdot 41", pos="left", size="footnotesize", color="accent", gap=5)
    c.label((22 * SX, 547 * SY), r"\text{primes for } n = 0, 1, \dots, 39", pos="below right", size="footnotesize")
