"""D4, Chapter 11, fig:drnd-lower. The lower bound of thm:drnd-sample-lower against the polynomial space, for k = 4.

For n = 5, ..., 100 the program computes the lower bound 1 + n + binom(n, 2) of thm:drnd-sample-lower on the size of
a 4-wise independent sample space for n variables, and the size p^4 of the space of thm:drnd-polynomial-space, with p
the least prime at least n. The vertical axis is log10 of the size. The program checks that the bound is below the
size of the space for every n, and the values 5051 and 101^4 = 104060401 at n = 100.
"""

from math import comb, log10

from mhb.figlib import FULL, figure, style

NS = list(range(5, 101))


def is_prime(q):
    return q >= 2 and all(q % d for d in range(2, int(q ** 0.5) + 1))


def least_prime(n):
    q = n
    while not is_prime(q):
        q += 1
    return q


BOUND = [1 + n + comb(n, 2) for n in NS]
SPACE = [least_prime(n) ** 4 for n in NS]

assert all(b < s for b, s in zip(BOUND, SPACE))
assert (BOUND[-1], least_prime(100), SPACE[-1]) == (5051, 101, 104060401)

ALT = ("A plot against n from 5 to 100, with the vertical axis on a logarithmic scale from 1 to above 10^8. A solid curve "
       "for the lower bound 1 + n + n(n-1)/2 rises slowly to 5051 at n = 100. A dashed staircase for the size p^4 of "
       "the polynomial space lies far above it and reaches about 10^8 at n = 100.")


@figure("d4-drnd-lower", size=(FULL, 2.2), aspect="auto", alt=ALT)
def lower(c):
    # x is n / 10, so that the two axes have units of one size
    c.axes(0, 10.4, 0, 9, xlabel="n", ylabel="", xticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["0", "20", "40", "60", "80", "100"], yticks=[0, 2, 4, 6, 8],
           yticklabels=["1", "10^2", "10^4", "10^6", "10^8"])
    c.polyline([(n / 10, log10(b)) for n, b in zip(NS, BOUND)], color="series1", width=style.CURVE)
    pts = []
    for n, s in zip(NS, SPACE):
        pts += [(n / 10 - 0.05, log10(s)), (n / 10 + 0.05, log10(s))]
    c.polyline(pts, color="series2", width=style.CURVE, dash="dashed")
    c.label((8, log10(BOUND[NS.index(80)])), r"1 + n + \tbinom{n}{2}", pos="below right", size="footnotesize",
            color="series1")
    c.label((6, log10(SPACE[NS.index(60)])), "p^4", pos="above left", size="footnotesize", color="series2")
