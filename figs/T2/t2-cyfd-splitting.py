"""T2, Chapter 9, fig:cyfd-splitting. The residue degree of the primes below 50 in Q(zeta_n) for n = 5, 7 and 23.

The program finds the order of p modulo n and checks that it divides phi(n), that p splits completely exactly when p = 1
modulo n, and for n = 5 that the number of factors of Phi_5 modulo p, found from its roots, agrees with f = 1.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 50) if all(p % q for q in range(2, p))]
ROWS = {}
for n in (5, 7, 23):
    row = []
    for p in PRIMES:
        if p == n:
            row.append(0)
            continue
        f = next(j for j in range(1, n) if pow(p, j, n) == 1)
        assert (n - 1) % f == 0 and (f == 1) == (p % n == 1)
        if n == 5:
            assert (sum((x ** 4 + x ** 3 + x * x + x + 1) % p == 0 for x in range(p)) == 4) == (f == 1)
        row.append(f)
    ROWS[n] = row
assert [p for p, f in zip(PRIMES, ROWS[23]) if f == 1] == [47] and set(ROWS[23]) == {0, 1, 11, 22}
assert ROWS[23][0] == 11 and ROWS[7][:4] == [3, 6, 6, 0]

ALT = ("A table with the primes from 2 to 47 as columns and n = 5, 7 and 23 as rows. Each box has the residue degree f. "
       "Dark boxes with f = 1 are 11, 31 and 41 for n = 5, 29 and 43 for n = 7, and 47 for n = 23. The letter R is at 5, 7 "
       "and 23.")


@figure("t2-cyfd-splitting", size=(FULL, 1.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.3, 15.1, -0.1, 4.1)
    c.label((-1.35, 3.55), "p", pos="center", size="footnotesize")
    for k, p in enumerate(PRIMES):
        c.label((k + 0.5, 3.55), str(p), pos="center", size="footnotesize")
    for j, (n, row) in enumerate(ROWS.items()):
        y = 2 - j
        c.label((-1.35, y + 0.5), f"n = {n}", pos="center", size="footnotesize")
        for k, f in enumerate(row):
            box = [(k + 0.06, y + 0.06), (k + 0.94, y + 0.06), (k + 0.94, y + 0.94), (k + 0.06, y + 0.94)]
            c.polygon(box, fill="accent" if f == 1 else tint("accent", 0.85) if f else "white", color=tint("accent", 0.5), width=0.5)
            c.label((k + 0.5, y + 0.5), str(f) if f else "R", pos="center", size="footnotesize", color="white" if f == 1 else "ink")
