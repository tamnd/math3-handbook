"""N16, Chapter 4, fig:wmx-markov-error. The error of the Markov shift with the eigenvalue 0.4 on a logarithmic scale.

The dots are pi_0 (P^n)_00 - pi_0^2 with the powers of P in floating point. The line is log10(5/36 0.4^n). The program
asserts the exact formula with fractions for each n, that the dots are on the line up to n = 25, that the error at
n = 25 is 1.6e-11, and that all differences from n = 42 on are between 1e-16 and 2e-15 and not on the line.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N = 44


def powers(p):
    one = p[0][0] / p[0][0]
    q = ((one, one - one), (one - one, one))
    for _ in range(N + 1):
        yield q[0][0]
        q = tuple(tuple(sum(q[i][k] * p[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


EXACT = [Fr(5, 6) * q - Fr(25, 36) for q in powers(((Fr(9, 10), Fr(1, 10)), (Fr(1, 2), Fr(1, 2))))]
FLOAT = [5 / 6 * q - 25 / 36 for q in powers(((0.9, 0.1), (0.5, 0.5)))]
assert all(e == Fr(5, 36) * Fr(2, 5) ** n for n, e in enumerate(EXACT))
LINE = [math.log10(e) for e in EXACT]
DOTS = [(n, math.log10(abs(v))) for n, v in enumerate(FLOAT) if v]
assert all(abs(y - LINE[n]) < 0.01 for n, y in DOTS if n <= 25)
assert f"{float(EXACT[25]):.1e}" == "1.6e-11"
assert all(1e-16 < abs(v) < 2e-15 for v in FLOAT[42:]) and all(abs(y - LINE[n]) > 0.5 for n, y in DOTS if n >= 42)

ALT = ("A graph with a logarithmic scale from 1 down to 10 to the minus 18. A straight line falls from 0.14 with a "
       "constant slope. The dots follow it for about 35 steps and then stay near 10 to the minus 15.")


@figure("n16-wmx-markov-error", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def error(c):
    for y in range(-16, 1, 4):
        c.segment((0, y), (N + 1, y), color="light", width=0.5)
        c.label((0, y), "1" if y == 0 else f"10^{{{y}}}", pos="left", size="scriptsize", gap=4)
    c.segment((0, -18.6), (0, 0.6), color="ink", width=0.7)
    c.arrow((0, -18.6), (N + 2.5, -18.6), color="ink", width=0.7)
    c.label((N + 2.5, -18.6), "n", pos="right", size="footnotesize")
    for n in range(0, N + 1, 10):
        c.tick((n, -18.6), (0, 1))
        c.label((n, -18.6), str(n), pos="below", size="scriptsize", gap=4)
    c.segment((0, LINE[0]), (N, LINE[N]), color="ink", width=1.0)
    for p in DOTS:
        c.point(p, color="accent", r=1.7)
    c.label((19, -6), r"\tfrac{5}{36} \cdot 0.4^n", pos="right", size="footnotesize", gap=4)
