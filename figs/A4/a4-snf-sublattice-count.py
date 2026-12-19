"""A4, Chapter 9, fig:snf-sublattice-count. The subgroups of index n in Z^2, split by the shape of the quotient.

By prop:snf-sublattice-count the subgroups of index n are the Hermite forms (a, b), (0, d) with ad = n and
0 <= b < d, so there are sigma(n) of them, and the quotient is cyclic exactly when gcd(a, b, d) = 1. The program
counts both from the Hermite forms, checks the totals against sigma(n) and the cyclic count against
psi(n) = n prod_{p | n} (1 + 1/p) (exr:snf-sublattice-count), and checks the values 72 + 19 for n = 36.
"""

from math import gcd

from mhb.figlib import FULL, figure

NMAX = 40


def forms(n):
    return [(a, b, n // a) for a in range(1, n + 1) if n % a == 0 for b in range(n // a)]


def sigma(n):
    return sum(a for a in range(1, n + 1) if n % a == 0)


def psi(n):
    out, m, p = n, n, 2
    while m > 1:
        if m % p == 0:
            out = out * (p + 1) // p
            while m % p == 0:
                m //= p
        p += 1
    return out


TOTAL = {n: len(forms(n)) for n in range(1, NMAX + 1)}
CYC = {n: sum(1 for a, b, d in forms(n) if gcd(gcd(a, b), d) == 1) for n in range(1, NMAX + 1)}
assert all(TOTAL[n] == sigma(n) and CYC[n] == psi(n) for n in TOTAL)
assert (CYC[36], TOTAL[36] - CYC[36]) == (72, 19) and (CYC[12], TOTAL[12] - CYC[12]) == (24, 4)
SQUAREFREE = [n for n in TOTAL if all(n % (p * p) for p in range(2, 7))]
assert all(TOTAL[n] == CYC[n] for n in SQUAREFREE)
assert all(TOTAL[n] > CYC[n] for n in TOTAL if n not in SQUAREFREE)
assert max(TOTAL.values()) <= 100

ALT = ("A bar chart for n from 1 to 40 with the vertical axis from 0 to 100. Each bar has height sigma(n). Its lower "
       "part, in grey, counts the subgroups with a cyclic quotient. An upper part, in colour, appears only when n has "
       "a square factor, as for n = 4, 8, 9, 12 and 36. The tallest bar is at n = 36, with 72 + 19 = 91.")


@figure("a4-snf-sublattice-count", size=(FULL, 2.3), aspect="auto", alt=ALT)
def count(c):
    c.axes(0, NMAX + 0.8, 0, 105, xlabel="n", ylabel="", xticks=[1, 10, 20, 30, 40], yticks=[0, 25, 50, 75, 100],
           grid=False, over=1.0)
    w = 0.36
    for n in TOTAL:
        c.region([(n - w, 0), (n + w, 0), (n + w, CYC[n]), (n - w, CYC[n])], color="muted", k=0.7)
        if TOTAL[n] > CYC[n]:
            c.region([(n - w, CYC[n]), (n + w, CYC[n]), (n + w, TOTAL[n]), (n - w, TOTAL[n])], color="accent", k=0.45)
    c.label((36, TOTAL[36]), "72 + 19", pos="above", size="scriptsize")
