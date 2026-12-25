"""D5, Chapter 5, fig:ffc-primitive. The numbers of irreducible and of primitive polynomials over F_2, degrees 1 to 12.

The number of irreducible polynomials of degree m is the sum of mu(d) 2^(m/d) over d | m, divided by m, and the number of
primitive ones is phi(2^m - 1)/m. For m <= 8 the program also finds both numbers by going through all polynomials.
"""

from math import gcd, log10

from mhb.figlib import FULL, figure

M = range(1, 13)


def mu(n):
    s = 1
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            s = -s
    return s


IRR = [sum(mu(d) * 2 ** (m // d) for d in range(1, m + 1) if m % d == 0) // m for m in M]
PRIM = [sum(gcd(k, 2**m - 1) == 1 for k in range(1, 2**m)) // m for m in M]
assert IRR == [2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335]
assert PRIM == [1, 1, 2, 2, 6, 6, 18, 16, 48, 60, 176, 144]


def mod(a, f):
    while a.bit_length() >= f.bit_length():
        a ^= f << (a.bit_length() - f.bit_length())
    return a


def order(f):
    a, k = mod(2, f), 1
    while a != 1:
        a, k = mod(a << 1, f), k + 1
    return k


for m in range(1, 9):
    irr = [f for f in range(2**m, 2 ** (m + 1)) if all(mod(f, g) for g in range(2, 2 ** (m // 2 + 1)))]
    assert len(irr) == IRR[m - 1]
    assert sum(f & 1 and order(f) == 2**m - 1 for f in irr) == PRIM[m - 1]

ALT = ("A plot for the degrees m from 1 to 12 with a logarithmic vertical axis from 1 to about 500. Hollow points for the "
       "irreducible polynomials rise from 2 and 1 to 335. Filled points for the primitive ones lie below them or at the "
       "same place. Both points agree for m = 2, 3, 5 and 7, and the gap is widest for m = 12, with 335 and 144.")


@figure("d5-ffc-primitive", size=(FULL, 2.5), aspect="auto", alt=ALT)
def counts(c):
    c.axes(0, 12.5, 0, 2.75, xlabel="m", ylabel="", xticks=list(M), yticks=[0, 1, 2],
           yticklabels=["1", "10", "100"], over=0.12, zero="")
    for m, a, b in zip(M, IRR, PRIM):
        if a != b:
            c.segment((m, log10(b)), (m, log10(a)), color="muted", width=0.6)
        c.point((m, log10(a)), color="ink", hollow=True, r=3.4)
        c.point((m, log10(b)), color="accent", r=2.0)
    c.point((1, 2.45), color="ink", hollow=True, r=3.4)
    c.text((1, 2.45), "irreducible", pos="right", size="footnotesize", gap=6)
    c.point((1, 2.1), color="accent", r=2.0)
    c.text((1, 2.1), "primitive", pos="right", size="footnotesize", gap=6, color="accent")
