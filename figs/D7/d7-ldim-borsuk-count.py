"""D7, Chapter 8, fig:ldim-borsuk-count. The forced number of parts and the allowed number of parts for p = 7, 11, 13, 17.

The method: the forced number is the quotient binom(4p-1, 2p-1) / binom(4p-1, p-1), rounded up, and the allowed number is
binom(4p, 2), one more than the dimension. All numbers are exact integers.
"""

from math import comb, log10

from mhb.figlib import FULL, figure

PRIMES = [7, 11, 13, 17]
FORCED = {p: -(-comb(4 * p - 1, 2 * p - 1) // comb(4 * p - 1, p - 1)) for p in PRIMES}
ALLOWED = {p: comb(4 * p, 2) for p in PRIMES}
assert comb(51, 25) == 247959266474052 and comb(51, 12) == 158753389900
assert FORCED == {7: 68, 11: 549, 13: 1562, 17: 12660}
assert ALLOWED == {7: 378, 11: 946, 13: 1326, 17: 2278}
assert [FORCED[p] > ALLOWED[p] for p in PRIMES] == [False, False, True, True]
ALT = ("A diagram with the primes 7, 11, 13 and 17 on the horizontal axis and a logarithmic vertical axis from 10 to 100000. "
       "Filled points at 68, 549, 1562 and 12660 lie nearly on a steep line. Hollow points at 378, 946, 1326 and 2278 rise "
       "slowly. The two curves cross between 11 and 13.")


@figure("d7-ldim-borsuk-count", size=(FULL, 2.7), aspect="auto", alt=ALT)
def count(c):
    c.axes(5.5, 18.5, 1, 5, xlabel="p", ylabel="", xticks=PRIMES, yticks=[1, 2, 3, 4, 5],
           yticklabels=["10", "10^2", "10^3", "10^4", "10^5"], origin=(5.5, 1), zero="", grid=True)
    for data, col, hollow in ((ALLOWED, "ink", True), (FORCED, "accent", False)):
        pts = [(p, log10(data[p])) for p in PRIMES]
        c.curve(pts, color=col, width=1.0, dash="dashed" if hollow else "solid")
        for p, q in zip(PRIMES, pts, strict=True):
            c.point(q, r=2.6, color=col, hollow=hollow)
            up = (data[p] > (ALLOWED if data is FORCED else FORCED)[p])
            c.label((p, q[1] + (0.3 if up else -0.3)), str(data[p]), pos="center", size="footnotesize", color=col,
                    halo=True)
