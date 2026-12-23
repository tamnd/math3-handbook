"""T3, Chapter 8, fig:ansg-four-factors. The coefficients b(n) of the product of four series for D = -3 and D = -4.

The program multiplies the four series and checks that no coefficient is negative."""
from _anpt import primes
from _anzr import chi
from mhb.figlib import FULL, figure

N = 200
A, B = chi(-3), chi(-4)
b = [0] + [1] * N                                               # the coefficients of zeta(s)
for v in (lambda n: A[n % 3], lambda n: B[n % 4], lambda n: A[n % 3] * B[n % 4]):
    b = [0] + [sum(b[d] * v(n // d) for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]
assert min(b) == 0 and [n for n in range(1, 27) if b[n]] == [1, 4, 9, 13, 16, 25]
assert [b[n] for n in (1, 4, 9, 13, 16, 25)] == [1, 1, 1, 4, 1, 2]
PRIMES = [p for p in primes(N) if b[p]]
assert PRIMES == [p for p in primes(N) if p % 12 == 1] == [13, 37, 61, 73, 97, 109, 157, 181, 193]
assert all(b[p] == 4 for p in PRIMES) and max(b) == b[169] == 10
ALT = ("Bars over the numbers n up to 200, each with a circle at its top. Most numbers have the value 0. The squares 1, 4, "
       "9, 16 have the value 1, the number 25 has 2, and the nine primes that leave the rest 1 modulo 12 have the value 4. "
       "The highest circle is at 169 with the value 10. Nothing lies below the axis.")


@figure("t3-ansg-four-factors", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def four_factors(c):
    c.axes(0, 10, 0, 10, xlabel="n", ylabel="b(n)", xticks=[2.5, 5, 7.5, 10], xticklabels=["50", "100", "150", "200"],
           yticks=[2, 4, 6, 8, 10], over=0.4, zero="0")
    for n in range(1, N + 1):
        if b[n]:
            c.segment((n / 20, 0), (n / 20, b[n]), color="muted", width=0.6)
            c.point((n / 20, b[n]), color="accent", hollow=True, r=1.9)
    for p in (13, 37, 61, 73):
        c.label((p / 20, 4), str(p), pos="above", size="scriptsize", gap=3.5)
    c.label((169 / 20, 10), "169", pos="right", size="scriptsize", gap=3.5)
