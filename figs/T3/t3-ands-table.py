"""T3, Chapter 1, fig:ands-table. The coefficients of five series built from zeta(s) and zeta(2s), for n up to 30.

The program multiplies the series and compares with the definitions of the functions."""

from _ands import divisors, exponents, mu
from mhb.figlib import FULL, figure, tint

N = 30
one = [0] + [1] * N
mob = [0] + [mu(n) for n in range(1, N + 1)]
square = [0] + [int(int(n ** 0.5 + 0.5) ** 2 == n) for n in range(1, N + 1)]
inverse = [0] * (N + 1)          # the coefficients of 1/zeta(2s)
for k in range(1, 6):
    inverse[k * k] = mu(k)


def conv(f, g):
    return [0] + [sum(f[d] * g[n // d] for d in divisors(n)) for n in range(1, N + 1)]


free = conv(one, inverse)
liouville = conv(square, mob)
two = conv(conv(one, one), inverse)
for n in range(1, N + 1):
    es = exponents(n)
    assert free[n] == mu(n) ** 2 and liouville[n] == (-1) ** sum(es) and two[n] == 2 ** len(es)
assert conv(square, free) == one
ROWS = ((r"\zeta(2s)", square), (r"\zeta(s)/\zeta(2s)", free), (r"1/\zeta(s)", mob),
        (r"\zeta(2s)/\zeta(s)", liouville), (r"\zeta(s)^2/\zeta(2s)", two))
ALT = ("Five rows of 30 places for n from 1 to 30. zeta(2s) has the coefficient 1 at 1, 4, 9, 16 and 25 only. "
       "zeta(s)/zeta(2s) has 1 at the squarefree numbers. 1/zeta(s) has 1 and -1 at the squarefree numbers and 0 "
       "elsewhere. zeta(2s)/zeta(s) has 1 or -1 at every n. zeta(s) squared over zeta(2s) has 1 at 1, 2 at the prime "
       "powers, 4 at the numbers with two different primes and 8 at 30.")


@figure("t3-ands-table", size=(FULL, 1.55), alt=ALT)
def table(c):
    h, r = 1.45, 0.40
    for i, (name, a) in enumerate(ROWS):
        y = -i * h
        c.label((0.3, y), name, pos="left", size="footnotesize")
        for n in range(1, N + 1):
            box = [(n - r, y - r), (n + r, y - r), (n + r, y + r), (n - r, y + r)]
            if a[n] == 0:
                c.point((n, y), color="muted", r=0.6)
            elif a[n] == 1:
                c.polygon(box, fill="accent", color="accent", width=0.5)
            elif a[n] == -1:
                c.polygon(box, color="accent", width=0.6)
            else:
                c.polygon(box, fill=tint("accent", 0.8), color="accent", width=0.4)
                c.label((n, y), str(a[n]), pos="center", size="tiny", gap=0)
    for n in (1, 5, 10, 15, 20, 25, 30):
        c.label((n, 0.5), str(n), pos="above", size="scriptsize", gap=2)
