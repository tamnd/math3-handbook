"""T1, Chapter 3, fig:qres-two. The symbols (-1/p), (2/p) and (-2/p) by the class of p modulo 8.

A table with the four classes 1, 3, 5, 7 of p modulo 8 as columns, three rows for -1, 2 and -2, and a cell +1 (blue)
or -1 (orange). Below each column, the primes p < 60 of that class. The program computes the symbols by Euler's
criterion for every prime below 1000 and checks that they depend only on p mod 8 as the table says.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(3, 1000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def leg(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 1 if r == 1 else -1


TABLE = {-1: {1: 1, 3: -1, 5: 1, 7: -1}, 2: {1: 1, 3: -1, 5: -1, 7: 1}, -2: {1: 1, 3: 1, 5: -1, 7: -1}}
assert all(leg(a, p) == TABLE[a][p % 8] for a in TABLE for p in PRIMES)

ALT = ("A table with columns p congruent to 1, 3, 5 and 7 modulo 8 and rows minus 1, 2 and minus 2. The row of minus 1 "
       "reads plus, minus, plus, minus. The row of 2 reads plus, minus, minus, plus. The row of minus 2 reads plus, "
       "plus, minus, minus. Under each column are the primes below 60 of that class.")


@figure("t1-qres-two", size=(FULL, 1.7), alt=ALT)
def table(c):
    w, h = 1.25, 0.3
    names = {-1: r"$(-1/p)$", 2: r"$(2/p)$", -2: r"$(-2/p)$"}
    for j, r in enumerate((1, 3, 5, 7)):
        x = 1.2 + j * w
        c.text((x, 0.35), rf"$p \equiv {r} \pmod 8$", pos="center", size="footnotesize")
        ps = [str(p) for p in PRIMES if p % 8 == r and p < 60]
        c.text((x, -3 * h - 0.05), ", ".join(ps), pos="center", size="scriptsize", color="muted")
    for i, a in enumerate((-1, 2, -2)):
        y = -i * h
        c.text((0.25, y), names[a], pos="center", size="footnotesize")
        for j, r in enumerate((1, 3, 5, 7)):
            x = 1.2 + j * w
            v = TABLE[a][r]
            col = "series1" if v == 1 else "series2"
            c.rounded_rect(x - w / 2 + 0.05, y - h / 2 + 0.03, x + w / 2 - 0.05, y + h / 2 - 0.03, 0.03,
                           color=tint(col, 0.6), width=0.3, fill=tint(col, 0.85))
            c.label((x, y), "+1" if v == 1 else "-1", pos="center", size="footnotesize")
