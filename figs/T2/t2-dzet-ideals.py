"""T2, Chapter 10, fig:dzet-ideals. The number of ideals of Z[cbrt 2] with norm at most X, and the line 0.8146 X.

The program finds how each prime splits from the cubes modulo p, and multiplies the Euler factors as a Dirichlet series.
It checks the four counts 82, 820, 8144 and 81471 of the text for X = 10^2, ..., 10^5.
"""

import math

from mhb.figlib import FULL, figure

LIMIT = 10 ** 5


def degrees(p):                                        # the residue degrees of the primes over p
    if p in (2, 3):
        return [1]
    if p % 3 == 2:
        return [1, 2]
    return [1, 1, 1] if pow(2, (p - 1) // 3, p) == 1 else [3]


SIEVE = bytearray([1]) * (LIMIT + 1)
SIEVE[0] = SIEVE[1] = 0
COEFF = [0] * (LIMIT + 1)
COEFF[1] = 1
for p in range(2, LIMIT + 1):
    if SIEVE[p]:
        SIEVE[p * p::p] = bytearray(len(range(p * p, LIMIT + 1, p)))
        for f in degrees(p):
            step = p ** f
            if step <= LIMIT:
                for k in range(1, LIMIT // step + 1):  # multiply by 1/(1 - T^step) as a Dirichlet series
                    COEFF[k * step] += COEFF[k]
COUNT = [0]
for m in range(1, LIMIT + 1):
    COUNT.append(COUNT[-1] + COEFF[m])
assert [COUNT[10 ** k] for k in (2, 3, 4, 5)] == [82, 820, 8144, 81471]

REG = math.log(1 + 2 ** (1 / 3) + 4 ** (1 / 3))        # the fundamental unit 1 + a + a^2 = 1/(a - 1)
SLOPE = 2 * math.pi * REG / math.sqrt(108)
assert abs(SLOPE - 0.8146) < 5e-5

TOP = 60
ALT = (f"A staircase from 0 to the height {COUNT[TOP]} at X = {TOP}. It stays close to a dashed line through 0 with the slope 0.8146.")


@figure("t2-dzet-ideals", size=(4.55, 2.6), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, TOP, 0, 50, xlabel="X", ylabel="I_K(X)", xticks=(10, 20, 30, 40, 50, 60), yticks=(10, 20, 30, 40, 50), over=1.5)
    c.segment((0, 0), (TOP, SLOPE * TOP), color="muted", width=0.9, dash="dashed")
    pts = [(0, 0)]
    for m in range(1, TOP + 1):
        if COEFF[m]:
            pts += [(m, COUNT[m - 1]), (m, COUNT[m])]
    c.polyline(pts + [(TOP, COUNT[TOP])], color="accent", width=1.1)
    c.label((42, SLOPE * 42), "0.8146\\,X", pos="below right", color="muted", size="footnotesize", gap=8)
