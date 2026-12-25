"""T2, Chapter 8, fig:qfld-character. The character of Q(sqrt(-23)) on the residues modulo 23.

The values are computed from the splitting of primes: chi(p) is the number of roots of x^2 - x + 6 modulo p, minus 1.
The program checks that chi depends on p modulo 23 only (primes below 2000), that chi is multiplicative and odd, and
that eleven residues have the value 1.
"""

import math

from mhb.figlib import figure

CHI = {0: 0}
for p in range(2, 2000):
    if all(p % q for q in range(2, int(p ** 0.5) + 1)) and p != 23:
        v = sum((x * x - x + 6) % p == 0 for x in range(p)) - 1
        assert CHI.setdefault(p % 23, v) == v
assert len(CHI) == 23 and sum(v == 1 for v in CHI.values()) == 11
assert all(CHI[a * b % 23] == CHI[a] * CHI[b] for a in CHI for b in CHI)
assert all(CHI[(23 - a) % 23] == -CHI[a] for a in CHI)

ALT = ("Twenty-three points on a circle, numbered 0 to 22 clockwise from the top. At 0 is a cross. The points 1, 2, 3, "
       "4, 6, 8, 9, 12, 13, 16 and 18 are filled and the other eleven are hollow. Three dotted lines join 1 to 22, 2 "
       "to 21 and 3 to 20, and each has one filled and one hollow end.")
assert [a for a in sorted(CHI) if CHI[a] == 1] == [1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18]


@figure("t2-qfld-character", size=(3.3, 3.0), alt=ALT)
def plot(c):
    at = {n: (math.sin(2 * math.pi * n / 23), math.cos(2 * math.pi * n / 23)) for n in range(23)}
    c.circle((0, 0), 1, color="light", width=0.7)
    for n in (1, 2, 3):
        c.segment(at[n], at[23 - n], color="muted", width=0.7, dash="dotted")
    e = 0.035
    c.segment((-e, 1 - e), (e, 1 + e), color="ink", width=0.9)
    c.segment((-e, 1 + e), (e, 1 - e), color="ink", width=0.9)
    for n, p in at.items():
        if n:
            c.point(p, color="accent" if CHI[n] == 1 else "ink", hollow=CHI[n] == -1, r=2.6)
        c.label((1.14 * p[0], 1.14 * p[1]), str(n), pos="center", size="footnotesize")
    c.label((0, 0), r"\chi_{-23}", pos="center")
