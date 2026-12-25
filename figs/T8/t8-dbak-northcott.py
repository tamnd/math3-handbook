"""T8, Chapter 6, fig:dbak-northcott. The algebraic numbers of degree at most 2 and height at most 0.7.

The program runs over all primitive polynomials ax^2 + bx + c whose coefficients satisfy the bound of the proof, keeps the
irreducible ones with log M <= 1.4, adds the rational numbers, and checks the count 7 + 350 = 357 and the closure under 1/x.
"""

from math import exp, gcd, isqrt, log, sqrt

from mhb.figlib import figure

T = 0.7
B = int(exp(2 * T))
RAT = sorted({(p, q) for q in range(1, 3) for p in range(-2, 3) if gcd(p, q) == 1 and log(max(abs(p), q)) <= T})
KEPT, PTS = set(), []
for a in range(1, B + 1):
    for b in range(-2 * B, 2 * B + 1):
        for c0 in range(-B, B + 1):
            disc = b * b - 4 * a * c0
            if gcd(gcd(a, b), c0) != 1 or (disc >= 0 and isqrt(disc) ** 2 == disc):
                continue
            s = sqrt(abs(disc)) / (2 * a)
            m = -b / (2 * a)
            r = [(m + s, 0.0), (m - s, 0.0)] if disc > 0 else [(m, s), (m, -s)]
            big = a
            for x, y in r:
                big *= max(1.0, sqrt(x * x + y * y))
            if log(big) <= 2 * T:
                KEPT.add((a, b, c0))
                PTS += r
assert len(RAT) == 7 and len(PTS) == 350
assert all(((c0, b, a) if c0 > 0 else (-c0, -b, -a)) in KEPT for a, b, c0 in KEPT)

ALT = ("Small points in the complex plane, symmetric in both axes. Many are on the real axis between -4 and 4, on the unit circle "
       "and near it, and none has an absolute value above 2 off the real axis. Seven larger points mark 0, 1, -1, 2, -2, 1/2, -1/2.")


@figure("t8-dbak-northcott", size=(4.7, 2.6), alt=ALT)
def plot(c):
    c.view(-4.25, 4.25, -2.2, 2.2)
    c.segment((-4.2, 0), (4.2, 0), color="light", width=0.6)
    c.segment((0, -2.15), (0, 2.15), color="light", width=0.6)
    c.circle((0, 0), 1, color="muted", width=0.5)
    for p in PTS:
        c.point(p, color="ink", r=0.95)
    for p, q in RAT:
        c.point((p / q, 0), color="accent", r=2.2)
    c.label((2, -0.12), "2", pos="below", size="footnotesize", color="accent")
    c.label((-2, -0.12), "-2", pos="below", size="footnotesize", color="accent")
