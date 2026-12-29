"""D15, Chapter 2, fig:bins-layers. For n = 10^6 balls in n bins, the number nu_i of bins with load at least i, as
log10 values, after one run with one choice and one run with two choices (the generator random.Random(7) of
Python), and the layers beta_6, ..., beta_9 of the proof of thm:bins-two-choices, with beta_6 = n/(2e) and
beta_(i+1) = e beta_i^2/n.

The program checks beta_7 = 91970, beta_8 = 22992 and beta_9 = 1437 (to the nearest integer), that i* = 9 is the
first layer with n p_i < 2 ln n, that the measured counts with two choices lie below the layers where both exist,
and that the run with two choices has a largest load of at most 5, against at least 7 with one choice.
"""

import math
import random

from mhb.figlib import figure, style

N = 10 ** 6
BETA = {6: N / (2 * math.e)}
for i in range(6, 10):
    BETA[i + 1] = math.e * BETA[i] ** 2 / N
assert round(BETA[7]) == 91970 and round(BETA[8]) == 22992 and round(BETA[9]) == 1437
assert [i for i in range(6, 11) if BETA[i] ** 2 / N < 2 * math.log(N)][0] == 9


def throw(n, d, rng):
    loads = [0] * n
    rnd = rng.random
    for _ in range(n):
        best = int(rnd() * n)
        for _ in range(d - 1):
            c = int(rnd() * n)
            if loads[c] < loads[best]:
                best = c
        loads[best] += 1
    return loads


def at_least(loads):
    m = max(loads)
    c = [0] * (m + 1)
    for x in loads:
        c[x] += 1
    nu = [0] * (m + 1)
    s = 0
    for i in range(m, -1, -1):
        s += c[i]
        nu[i] = s
    return nu


RNG = random.Random(7)
ONE = at_least(throw(N, 1, RNG))
TWO = at_least(throw(N, 2, RNG))
assert len(TWO) - 1 <= 5 and len(ONE) - 1 >= 7
assert all(TWO[i] <= BETA[i] for i in range(6, len(TWO)))


def stair(nu, x0=1):
    pts = []
    for i in range(x0, len(nu)):
        y = math.log10(nu[i])
        pts += [(i - 0.5, y), (i + 0.5, y)]
    return pts


ALT = ("A plot of log10 of the number of bins with load at least i against i from 1 to 10, for a million balls. "
       "Three stairs fall from left to right. The stair of one choice, dashed, falls slowly from near 6 at i equal "
       "to 1 to 0 near i equal to 9 or 10. The solid stair of two choices falls steeply and ends at i equal to 4. "
       "The dotted stair of the bounds of the proof starts at i equal to 6 near 5.3 and drops at each step, to "
       "about 3.2 at i equal to 9.")


@figure("d15-bins-layers", size=(4.6, 2.8), aspect="auto", alt=ALT)
def draw(c):
    top = len(ONE)
    c.axes(0, max(top, 10) + 0.5, 0, 6.5, xlabel="i", ylabel="", xticks=list(range(1, max(top, 10) + 1)),
           yticks=[0, 2, 4, 6], yticklabels=["1", "10^2", "10^4", "10^6"], over=0.3, zero="")
    c.curve(stair(ONE), color="series1", width=style.CURVE, dash="dashed")
    c.curve(stair(TWO), color="series2", width=style.CURVE)
    bpts = []
    for i in range(6, 10):
        y = math.log10(BETA[i])
        bpts += [(i - 0.5, y), (i + 0.5, y)]
    c.curve(bpts, color="ink", width=style.CURVE, dash="dotted")
    for i in range(6, 10):
        c.label((i, math.log10(BETA[i])), rf"\beta_{i}", pos="above", size="footnotesize", gap=2)
    c.label((len(TWO) - 0.5, math.log10(TWO[-1])), r"\text{two choices}", pos="below left", size="footnotesize")
    c.label((4.5, math.log10(ONE[4])), r"\text{one choice}", pos="above right", size="footnotesize", gap=3)
