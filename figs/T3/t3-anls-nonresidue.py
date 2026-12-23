"""T3, Chapter 10, fig:anls-nonresidue. The shares of the odd primes below 10^5 by the least nonresidue, and the powers of 1/2.

The program checks the counts 4808, 2408, 1202, ..., 6, 1 of the 9591 primes, and the mean 3.6004."""

from collections import Counter
from math import log10

from _anpt import primes
from mhb.figlib import FULL, figure

P = primes(10 ** 5)[1:]
SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
LEAST = [next(q for q in SMALL if q % p and pow(q, (p - 1) // 2, p) == p - 1) for p in P]
N = Counter(LEAST)
COUNT = [N[q] for q in SMALL]
assert len(P) == 9591 and COUNT == [4808, 2408, 1202, 602, 306, 152, 65, 32, 9, 6, 1]
assert abs(sum(LEAST) / len(P) - 3.6004) < 1e-4
ALT = ("A plot with a logarithmic vertical scale and the eleven primes from 2 to 31 at equal steps on the horizontal axis. Rings "
       "at one half, one quarter and so on lie on a falling dashed line. Filled dots lie on the rings for the first six "
       "primes. Then they fall below the line, to about one fifth of the ring at 31.")


@figure("t3-anls-nonresidue", size=(FULL * 0.8, 2.7), aspect="auto", alt=ALT)
def shares(c):
    c.axes(0, 11.4, -4.2, 0, xlabel="n_p", ylabel="", xticks=list(range(1, 12)), xticklabels=[str(q) for q in SMALL],
           yticks=[-4, -3, -2, -1, 0], yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(0, -4.2),
           over=0.3, zero="")
    c.curve([(k, -k * log10(2)) for k in range(1, 12)], color="series2", dash="dashed", width=0.8)
    for k, n in enumerate(COUNT, 1):
        c.point((k, -k * log10(2)), hollow=True, r=2.8, color="series2")
        c.point((k, log10(n / len(P))), r=1.5, color="series1")
    c.label((5, -5 * log10(2)), "2^{-k}", pos="above right", size="small", color="series2", gap=5)
