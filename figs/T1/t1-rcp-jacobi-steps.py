"""T1, Chapter 4, fig:rcp-jacobi-steps. Computing (1001/9907) with the Jacobi symbol, beside Euclid's algorithm.

The left column lists the pairs (a, n) and the sign t of the Jacobi algorithm: reduce, take out factors 2, flip.
The pairs are (1001, 9907), (898, 1001), (449, 1001), (103, 449), (37, 103), (29, 37), (8, 29), (1, 29), and the answer
is -1. The right column lists the remainders 898, 103, 74, 29, 16, 13, 3, 1, 0 of Euclid's algorithm on the same
pair. The two runs take a similar number of steps. The program runs both and checks the lists.
"""

from mhb.figlib import FULL, figure


def jacobi_trace(a, n):
    """The pairs (a, n) with the sign t after each reduction, halving and flip."""
    t = 1
    out = [(a, n, t)]
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
            out.append((a, n, t))
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
        out.append((a, n, t))
    return out, (t if n == 1 else 0)


ROWS, ANS = jacobi_trace(1001, 9907)
assert ANS == -1
SIGN = {(a, n): t for a, n, t in ROWS}
JAC = [(1001, 9907), (898, 1001), (449, 1001), (103, 449), (37, 103), (29, 37), (8, 29), (1, 29)]
assert all(p in SIGN for p in JAC) and SIGN[(8, 29)] == 1 and SIGN[(1, 29)] == -1


def euclid(a, b):
    out = []
    while b:
        a, b = b, a % b
        out.append(b)
    return out


REM = euclid(9907, 1001)
assert REM == [898, 103, 74, 29, 16, 13, 3, 1, 0]

ALT = ("Two columns. Left, headed Jacobi: the pairs 1001 over 9907, 898 over 1001, 449 over 1001, 103 over 449, 37 "
       "over 103, 29 over 37, 8 over 29, 1 over 29, each with its sign t, ending with the answer -1. Right, headed "
       "Euclid: the remainders 898, 103, 74, 29, 16, 13, 3, 1, 0 of Euclid's algorithm on 9907 and 1001.")


@figure("t1-rcp-jacobi-steps", size=(FULL * 0.8, 2.4), alt=ALT)
def steps(c):
    h = 0.24
    c.text((0.6, 0.35), "Jacobi", pos="center", size="footnotesize", color="series1")
    c.text((2.1, 0.35), r"$t$", pos="center", size="footnotesize", color="series1")
    for i, (a, n) in enumerate(JAC):
        t = SIGN[(a, n)]
        c.label((0.6, -i * h), rf"({a}/{n})", pos="center", size="scriptsize")
        c.label((2.1, -i * h), "+1" if t == 1 else "-1", pos="center", size="scriptsize",
                color="ink" if t == 1 else "series2")
    c.label((0.6, -len(JAC) * h), r"= -1", pos="center", size="scriptsize", color="series2")
    c.text((3.6, 0.35), "Euclid", pos="center", size="footnotesize", color="series3")
    a, b = 9907, 1001
    for i, r in enumerate(REM):
        c.label((3.6, -i * h), rf"{a} = {a // b} \cdot {b} + {r}", pos="center", size="scriptsize")
        a, b = b, r
