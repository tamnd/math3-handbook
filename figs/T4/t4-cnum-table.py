"""T4, Chapter 11, fig:cnum-table.

The numbers 1 to 100 in a table with eight rows, one for each residue modulo 8, and the congruent numbers filled.
A number is congruent exactly when its squarefree part is, and for squarefree m <= 100 the answer is known: m is
congruent exactly when Tunnell's equality holds (for these m a point or a proof of rank 0 is on record). There
are 50 congruent numbers up to 100. The rows 5, 6 and 7 are full; row 1 has only 41 and 65, row 2 only 34, and
row 3 none.

The method: the program counts the integer solutions of Tunnell's four equations by brute force, takes the
squarefree part of each n, and checks the counts in the caption.
"""

from math import isqrt

from mhb.figlib import FULL, figure


def count(m, beta, gamma):
    """The number of integer (x, y, z) with x^2 + beta y^2 + gamma z^2 = m, and the number with z even."""
    tot = ev = 0
    for z in range(-isqrt(m // gamma), isqrt(m // gamma) + 1):
        for y in range(-isqrt(m // beta), isqrt(m // beta) + 1):
            r = m - beta * y * y - gamma * z * z
            if r >= 0 and isqrt(r) ** 2 == r:
                k = 1 if r == 0 else 2
                tot += k
                if z % 2 == 0:
                    ev += k
    return tot, ev


def tunnell(m):
    """Tunnell's equality for squarefree m: A(m) = 2B(m) if m is odd, C(m/2) = 2D(m/2) if m is even."""
    if m % 2:
        t, ev = count(m, 2, 8)
    else:
        t, ev = count(m // 2, 4, 8)
    return t == 2 * (t - ev)


def sqfree(n):
    k = 2
    while k * k <= n:
        while n % (k * k) == 0:
            n //= k * k
        k += 1
    return n


CONG = {n for n in range(1, 101) if tunnell(sqfree(n))}
ROW = {r: [n for n in range(1, 101) if n % 8 == r] for r in range(8)}
assert len(CONG) == 50
for r in (5, 6, 7):
    assert len(ROW[r]) == 12 and set(ROW[r]) <= CONG
assert [n for n in ROW[1] if n in CONG] == [41, 65]
assert [n for n in ROW[2] if n in CONG] == [34]
assert [n for n in ROW[3] if n in CONG] == []
assert len([n for n in ROW[0] if n in CONG]) == 5 and len([n for n in ROW[4] if n in CONG]) == 6

ALT = ("A table of the numbers 1 to 100 in eight rows by their residue modulo 8, rows 1 to 7 and then 0, with the 50 "
       "congruent numbers in filled cells. Rows 5, 6 and 7 are filled completely. Row 1 has only 41 and 65 filled, "
       "row 2 only 34, and row 3 nothing. Row 4 has 20, 28, 52, 60, 84 and 92 filled, and row 0 has 24, 56, 80, 88 "
       "and 96.")


@figure("t4-cnum-table", size=(FULL, 2.9), aspect="equal", alt=ALT)
def table(c):
    c.view(-2.3, 13.2, -8.3, 0.25)
    for i, r in enumerate((1, 2, 3, 4, 5, 6, 7, 0)):
        y = -i - 0.5
        c.text((-0.35, y), rf"$n \equiv {r}$", pos="left", size="footnotesize")
        for j, n in enumerate(ROW[r]):
            x0, y0 = j, -i - 1
            box = [(x0 + 0.05, y0 + 0.05), (x0 + 0.95, y0 + 0.05), (x0 + 0.95, y0 + 0.95), (x0 + 0.05, y0 + 0.95)]
            if n in CONG:
                c.region(box, color="accent", k=0.55, edge="accent")
            else:
                c.polygon(box, color="light", width=0.4)
            c.text((j + 0.5, y), str(n), size="footnotesize")
