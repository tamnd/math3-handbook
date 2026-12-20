"""T4, Chapter 6, fig:ecff-sato-tate.

A histogram of the 1228 values a_p / (2 sqrt(p)) of fig:ecff-counts (y^2 + y = x^3 - x, primes p < 10^4 other than
37), in ten bins of width 0.2 on [-1, 1], scaled so that the bars have total area 1, beside the semicircle density
(2 / pi) sqrt(1 - t^2).

The method: the program recomputes the values as in t4-ecff-counts, sorts them into the bins, checks the counts
62, 109, 163, 129, 145, 160, 165, 131, 104, 60, and draws bars of height count / (1228 * 0.2).
"""

from math import pi, sqrt

from mhb.figlib import FULL, figure


def primes(n):
    s = bytearray([1]) * n
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n) if s[i]]


def count(p):
    if p == 2:
        return 1 + sum(1 for x in range(2) for y in range(2) if (y * y + y - x ** 3 + x) % 2 == 0)
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return 1 + sum(sq[(4 * x ** 3 - 4 * x + 1) % p] for x in range(p))


VALS = [(p + 1 - count(p)) / (2 * sqrt(p)) for p in primes(10000) if p != 37]
assert len(VALS) == 1228 and all(-1 < v < 1 for v in VALS)
BINS = [0] * 10
for v in VALS:
    BINS[min(9, int((v + 1) / 0.2))] += 1
assert BINS == [62, 109, 163, 129, 145, 160, 165, 131, 104, 60]
H = [b / (len(VALS) * 0.2) for b in BINS]
assert abs(sum(h * 0.2 for h in H) - 1) < 1e-12

ALT = ("Ten bars over the interval from -1 to 1, low at both ends and about 0.6 to 0.7 high in the middle, with a "
       "smooth half-ellipse curve through them that reaches 2 / pi, about 0.64, at t = 0 and falls to 0 at -1 and "
       "1. The bars follow the curve closely.")


@figure("t4-ecff-sato-tate", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def sato_tate(c):
    c.view(-1.45, 1.35, -0.13, 0.86)
    c.axes(-1.15, 1.1, 0, 0.75, xlabel="t", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0.2, 0.4, 0.6],
           origin=(-1.15, 0), over=0.05, zero="")
    for i, h in enumerate(H):
        x0 = -1 + 0.2 * i
        c.region([(x0, 0), (x0 + 0.2, 0), (x0 + 0.2, h), (x0, h)], color="series1", k=0.6, edge="series1",
                 width=0.5)
    c.function(lambda t: 2 / pi * sqrt(max(0.0, 1 - t * t)), -1, 1, n=300, color="series2", width=1.0)
    c.label((0.62, 2 / pi * sqrt(1 - 0.62 ** 2) + 0.03), r"\tfrac{2}{\pi}\sqrt{1 - t^2}", pos="above right",
            color="series2")
