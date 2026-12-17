"""P3, Chapter 2, fig:pexp-typewriter. The typewriter sequence: indicators that tend to 0 in probability and nowhere.

For n = 2^k + j with 0 <= j < 2^k, X_n is the indicator of [j 2^{-k}, (j + 1) 2^{-k}). Each column n shows the
interval where X_n = 1, of length 2^{-k}, so P(X_n = 1) -> 0. The intervals sweep [0, 1) once in each block 2^k <= n
< 2^{k+1}, so each point, such as ω = 0.3 (dashed), is hit once in each block, and X_n(ω) = 1 for infinitely many n.
The dots mark the hits of 0.3. The program checks that 0.3 is hit exactly once in each of the six blocks drawn.
"""

from mhb.figlib import FULL, figure

NMAX = 63
W0 = 0.3


def interval(n):
    k = n.bit_length() - 1
    j = n - (1 << k)
    return j / 2 ** k, (j + 1) / 2 ** k


hits = [n for n in range(1, NMAX + 1) if interval(n)[0] <= W0 < interval(n)[1]]
assert [n.bit_length() - 1 for n in hits] == [0, 1, 2, 3, 4, 5]

ALT = ("Against n from 1 to 63, vertical bars over [0, 1]: one bar of full height at n = 1, two half bars at "
       "n = 2, 3, four quarter bars at n = 4 to 7, and so on, each block sweeping the interval from bottom to top "
       "with shorter bars. A dashed horizontal line at 0.3 meets one bar in each block, marked by a dot.")


@figure("p3-pexp-typewriter", size=(FULL, 2.0), aspect="auto", alt=ALT)
def typewriter(c):
    c.axes(0, NMAX + 1, 0, 1, xlabel="n", ylabel=r"\omega", xticks=[1, 2, 4, 8, 16, 32, 63], yticks=[0.3, 1],
           origin=(0, 0), over=0.08)
    for n in range(1, NMAX + 1):
        lo, hi = interval(n)
        c.segment((n, lo), (n, hi), color="accent", width=1.6)
    c.helper((0, W0), (NMAX + 1, W0))
    for n in hits:
        c.point((n, W0), color="ink", r=1.4)
