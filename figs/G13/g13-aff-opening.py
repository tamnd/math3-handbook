"""G13, Chapter 2, fig:aff-opening. The number 90 as a function on Spec Z, over the primes from 2 to 13.

The program factors 90 and takes the order of the zero at each prime from the factorization. The curve is a polynomial
with a zero of this order at the place of each prime, so it touches the axis at 3 and crosses it at 2 and 5.
"""

from mhb.figlib import FULL, figure

N = 90
PRIMES = [2, 3, 5, 7, 11, 13]


def order(n, p):
    e = 0
    while n % p == 0:
        n, e = n // p, e + 1
    return e


ORDER = {p: order(N, p) for p in PRIMES}
VALUE = {p: N % p for p in PRIMES}
assert ORDER == {2: 1, 3: 2, 5: 1, 7: 0, 11: 0, 13: 0}
assert VALUE == {2: 0, 3: 0, 5: 0, 7: 6, 11: 2, 13: 12}
assert 2 ** ORDER[2] * 3 ** ORDER[3] * 5 ** ORDER[5] == N
X = {p: 1.6 * i for i, p in enumerate(PRIMES)}


def graph(x):
    y = 0.42
    for p in PRIMES:
        y *= ((x - X[p]) / 1.6) ** ORDER[p]
    return 1.7 * y / (1 + abs(y))          # keeps the zeros and their orders, and stays in the frame


assert all((abs(graph(X[p])) < 1e-12) == (VALUE[p] == 0) for p in PRIMES)
assert graph(X[2] - 0.4) > 0 > graph(X[3] - 0.4) and graph(X[3] + 0.4) < 0 < graph(X[5] + 0.4)

ALT = ("A horizontal line with six marked places, the primes 2, 3, 5, 7, 11 and 13. A curve, the graph of 90, crosses the "
       "line at 2 and at 5 and touches it at 3, and it stays above the line at 7, 11 and 13. Under each prime stand the "
       "value of 90 modulo the prime, which is 0, 0, 0, 6, 2 and 12, and the order of the zero, which is 1, 2, 1, 0, 0, 0.")


@figure("g13-aff-opening", size=(FULL, 2.35), alt=ALT)
def opening(c):
    end = X[13] + 0.7
    c.segment((-0.8, 0), (end, 0), color="muted", width=1.0)
    c.label((end, 0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    c.curve([(-0.62 + (X[13] + 1.12) * i / 300, graph(-0.62 + (X[13] + 1.12) * i / 300)) for i in range(301)])
    for name, y in (("prime", -1.25), ("value", -1.8), ("order", -2.35)):
        c.text((-1.1, y), name, pos="left", size="footnotesize")
    for p, x in X.items():
        c.segment((x, -0.95), (x, graph(x)), color="muted", width=0.5, dash="dashed")
        c.point((x, graph(x)), color="ink")
        c.label((x, -1.25), str(p), pos="center", size="small", color="accent")
        c.label((x, -1.8), str(VALUE[p]), pos="center", size="small")
        c.label((x, -2.35), str(ORDER[p]), pos="center", size="small")
