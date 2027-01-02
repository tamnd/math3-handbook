"""C23, Chapter 5, fig:epst-extinction. Against R0 in [0, 4]: the probability 1 - q of a large outbreak from one
infected person, for exponential infectious times (q = 1/R0) and for constant ones (q = exp(-R0 (1 - q))), and the
size z of a large outbreak, the root of 1 - z = exp(-R0 z), which is the same for both laws. For the constant
law 1 - q = z, so one curve shows both.

The program checks q = 1/2 and q = 0.2032 at R0 = 2 (cor:epst-extinction) and z = 0.7968.
"""

import math

from mhb.figlib import FULL, figure


def root(r0):
    """The largest root in [0, 1) of s = exp(-r0 (1 - s)), by iteration from 0; 1 for r0 <= 1."""
    if r0 <= 1:
        return 1.0
    s = 0.0
    for _ in range(2000000):
        t = math.exp(-r0 * (1 - s))
        if abs(t - s) < 1e-14:
            break
        s = t
    return t


def q_exp(r0):
    return min(1.0, 1 / r0) if r0 > 0 else 1.0


assert abs(q_exp(2) - 0.5) < 1e-12 and abs(root(2) - 0.2032) < 5e-5
assert abs(1 - root(2) - 0.7968) < 5e-5  # z solves 1 - z = exp(-R0 z), so z = 1 - q for the constant law
GRID = [k / 50 for k in range(1, 201)]

ALT = ("R0 from 0 to 4 across, probability from 0 to 1 up. All curves are 0 up to R0 = 1. The curve for constant "
       "infectious times rises fastest, to 0.80 at R0 = 2. The curve for exponential times rises to 0.5 at R0 = 2 "
       "and 0.75 at R0 = 4. The curve for constant times is also the size z of a large outbreak.")


@figure("c23-epst-extinction", size=(0.7 * FULL, 2.3), aspect="auto", alt=ALT)
def extinction(c):
    c.axes(0, 4.1, 0, 1.0, xlabel="R_0", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.08)
    c.curve([(r, 1 - q_exp(r)) for r in GRID], color="series1")
    c.curve([(r, 1 - root(r)) for r in GRID], color="series2")
    c.label((3, 1 - q_exp(3)), "1 - q,\\ \\text{exponential}", pos="below right", size="footnotesize",
            color="series1")
    c.label((1.6, 1 - root(1.6)), "1 - q = z,\\ \\text{constant}", pos="above left", size="footnotesize",
            color="series2")
