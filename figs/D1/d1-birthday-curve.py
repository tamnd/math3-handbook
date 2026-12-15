"""D1, Chapter 15, fig:birthday-curve. The probability of a shared birthday among n people, for N = 365 days.

The solid curve is the exact value 1 - q_n with q_n = prod_{i<n} (1 - i/N); the dashed curve is the lower bound
1 - exp(-n(n-1)/(2N)); the dots are simulated estimates. The method: the program computes q_n exactly, checks the
bound for all n <= 60, checks that 1 - q_n first passes 1/2 at n = 23 (with the value 0.5073), and runs the
simulation of the text with T = 20000 runs at n = 5, 10, ..., 60 from a seeded generator, checking that each estimate
is within 0.02 of the exact value.
"""

import math
import random

from mhb.figlib import WIDE, figure, style

N = 365
NMAX = 60


def exact(n):
    q = 1.0
    for i in range(n):
        q *= (N - i) / N
    return 1 - q


def bound(n):
    return 1 - math.exp(-n * (n - 1) / (2 * N))


for n in range(1, NMAX + 1):
    assert bound(n) <= exact(n) + 1e-12
assert exact(22) < 0.5 < exact(23) and abs(exact(23) - 0.5073) < 1e-4

rng = random.Random(15)
T = 20000


def shared(n):
    seen = set()
    for _ in range(n):
        d = rng.randrange(N)
        if d in seen:
            return True
        seen.add(d)
    return False


SIM = [(n, sum(shared(n) for _ in range(T)) / T) for n in range(5, NMAX + 1, 5)]
assert all(abs(p - exact(n)) < 0.02 for n, p in SIM)

ALT = ("A plot of the probability of a shared birthday against the number n of people, from 1 to 60. The solid curve "
       "rises slowly at first, passes 1/2 at n = 23, and is above 0.97 at n = 50. A dashed curve lies a little below "
       "it. Dots from a simulation at n = 5, 10, ..., 60 lie on the solid curve.")


@figure("d1-birthday-curve", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def birthday(c):
    c.axes(0, 61, 0, 1.0, xlabel="n", ylabel="", xticks=[10, 20, 23, 30, 40, 50, 60],
           xticklabels=["10", "20", "", "30", "40", "50", "60"], yticks=[0.5, 1.0], yticklabels=["1/2", "1"])
    c.curve([(n, exact(n)) for n in range(1, NMAX + 1)], color="accent")
    c.curve([(n, bound(n)) for n in range(1, NMAX + 1)], color="muted", width=style.CTRL, dash="dashed")
    for n, p in SIM:
        c.point((n, p), color="ink", r=1.4)
    c.segment((0, 0.5), (23, 0.5), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((23, 0), (23, exact(23)), color="muted", width=style.CONSTR, dash="dotted")
    c.label((23, 0), "23", pos="below", size="footnotesize", gap=2.6)
    c.label((0.5, 1.0), r"1 - q_n", pos="right", size="footnotesize")
