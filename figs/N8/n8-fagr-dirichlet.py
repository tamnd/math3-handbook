"""N8, Chapter 9, fig:fagr-dirichlet. The four Dirichlet characters mod 5.

The units mod 5 are the powers of 2: 2^0 = 1, 2^1 = 2, 2^2 = 4, 2^3 = 3. The character chi_k has chi_k(2^m) = i^(km),
and it is 0 at the multiples of 5. The table shows chi_k(n) for n = 0, ..., 9. The program checks chi_k(mn) = chi_k(m)
chi_k(n) for all m, n from 0 to 99 and that (1/4) sum_k conj(chi_k(a)) chi_k(n) is 1 for n = a mod 5 and 0 otherwise.
"""

from mhb.figlib import FULL, figure

LOG = {1: 0, 2: 1, 4: 2, 3: 3}
assert all(pow(2, m, 5) == a for a, m in LOG.items())


def power(k, n):
    """The exponent e with chi_k(n) = i^e, or None for the value 0."""
    return None if n % 5 == 0 else k * LOG[n % 5] % 4


def chi(k, n):
    e = power(k, n)
    return 0 if e is None else 1j ** e


for k in range(4):
    for m in range(100):
        for n in range(100):
            assert abs(chi(k, m * n) - chi(k, m) * chi(k, n)) < 1e-12
for a in range(1, 5):
    for n in range(20):
        s = sum(complex(chi(k, a)).conjugate() * chi(k, n) for k in range(4)) / 4
        assert abs(s - (1 if n % 5 == a else 0)) < 1e-12
assert [power(1, n) for n in (1, 2, 3, 4)] == [0, 1, 3, 2]

TEXT = ["1", "i", "-1", "-i"]
FILL = [("white", None), ("series1", 0.6), ("series2", 0.35), ("series3", 0.65)]

ALT = ("A table with four rows and ten columns. The columns are the numbers 0 to 9. All rows are 0 at 0 and 5, and "
       "the values repeat after five columns. At 1, 2, 3, 4 the row of chi_0 has 1, 1, 1, 1; the row of chi_1 has 1, i, "
       "-i, -1; the row of chi_2 has 1, -1, -1, 1; the row of chi_3 has 1, -i, i, -1.")


@figure("n8-fagr-dirichlet", size=(FULL * 0.9, 1.6), aspect="auto", alt=ALT)
def dirichlet(c):
    for k in range(4):
        for n in range(10):
            e = power(k, n)
            box = [(n, -k), (n + 1, -k), (n + 1, -k - 1), (n, -k - 1)]
            name, t = ("muted", 0.75) if e is None else FILL[e]
            if t is None:
                c.polygon(box, color="muted", width=0.4)
            else:
                c.region(box, color=name, k=t, edge="muted", width=0.4)
            c.label((n + 0.5, -k - 0.5), "0" if e is None else TEXT[e], pos="center", size="scriptsize")
        c.label((-0.1, -k - 0.5), rf"\chi_{k}(n)", pos="left", size="scriptsize")
    for n in range(10):
        c.label((n + 0.5, 0.4), str(n), pos="center", size="scriptsize")
    c.label((-0.1, 0.4), "n", pos="left", size="scriptsize")
    c.segment((5, 0.1), (5, -4.1), color="ink", width=1.0)
